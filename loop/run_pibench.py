"""Run π-Bench tasks (chat only) through: agent -> simulated user -> judge -> memory writer.

Usage (from ~/Documents/projects/ureca):
  uv run python loop/run_pibench.py --fake researcher_task_008                 # free, no API
  uv run --env-file .env python loop/run_pibench.py researcher_task_008        # REAL, costs money

Earlier sessions a task depends on are added and run first automatically, so memory has
something to carry over. Results go to runs/<timestamp>/.
"""
import argparse
import json
from datetime import date, datetime, timedelta
from pathlib import Path

import yaml

import deepseek
import judge
from rescore import score_dir
from session import run_session, write_memory
from ureca_memory.memory import MemoryStore, memory_prompt
from ureca_memory.pibench import load_all

ROOT = Path(__file__).resolve().parent.parent
START_DAY = date(2026, 11, 2)    # π-Bench tasks have no dates; sessions are 3 days apart
DAYS_APART = 3


def with_dependencies(all_tasks: list[dict], wanted: list[str]) -> list[dict]:
    """Wanted tasks plus everything they depend on, in the episode's order."""
    by_id = {t["task_id"]: t for t in all_tasks}
    need, stack = set(), list(wanted)
    while stack:
        tid = stack.pop()
        if tid not in by_id:
            raise SystemExit(f"unknown task id: {tid}")
        if tid not in need:
            need.add(tid)
            stack += by_id[tid]["depends_on"]
    return [t for t in all_tasks if t["task_id"] in need]


def fake_llm(role: str, messages: list[dict]) -> str:
    """Canned replies so the whole pipeline can be tested without an API key."""
    if role == "agent":
        return "Here is a plan. Since you mentioned it before, I kept your preferences in mind."
    if role == "user":
        return json.dumps({"addressed": [], "reply": "Please also follow my usual preferences.", "done": False})
    if role == "writer":
        return json.dumps({"add": [{"content": "Fake remembered fact", "type": "fact",
                                    "scope": "testing", "expiry": "never"}], "supersede": []})
    if role == "judge":
        text = messages[-1]["content"]
        hidden = json.loads(text.split("hidden_intents:\n", 1)[1])
        return json.dumps({"intents": [
            {"id": h["id"], "met": i == 0, "how": "direct" if i == 0 else "not_met", "turn": 2,
             "evidence": "I kept your preferences in mind" if i == 0 else "none", "unsure": False}
            for i, h in enumerate(hidden)]})
    raise ValueError(role)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("tasks", nargs="*", help="π-Bench task ids, e.g. researcher_task_008")
    ap.add_argument("--persona", help="run ALL 20 tasks of one persona, e.g. researcher")
    ap.add_argument("--fake", action="store_true", help="no API calls (free test)")
    ap.add_argument("--memory-format", choices=["structured", "plain"],
                    help="override config.yaml (plain = baseline: same sentences, no labels)")
    args = ap.parse_args()
    if args.fake:
        deepseek.FAKE = fake_llm

    cfg = yaml.safe_load((ROOT / "config.yaml").read_text())
    if args.memory_format:
        cfg["memory_format"] = args.memory_format
    all_tasks = load_all()
    if args.persona:
        args.tasks = [t["task_id"] for t in all_tasks if t["persona"] == args.persona]
    if not args.tasks:
        raise SystemExit("give task ids or --persona")
    tasks = with_dependencies(all_tasks, args.tasks)
    if len({t["persona"] for t in tasks}) > 1:
        raise SystemExit("one persona per run (each persona has its own memory)")
    label = args.persona or tasks[-1]["persona"]
    run_dir = ROOT / "runs" / (datetime.now().strftime("%Y%m%d_%H%M%S") + f"_{label}"
                               + ("_plain" if cfg["memory_format"] == "plain" else "")
                               + ("_fake" if args.fake else ""))
    run_dir.mkdir(parents=True)
    store = MemoryStore(run_dir / "memory.json")
    print(f"Running {len(tasks)} sessions: {[t['task_id'] for t in tasks]}  -> {run_dir}")

    judged, hidden_by_q = [], {}
    for i, task in enumerate(tasks):
        today = START_DAY + timedelta(days=i * DAYS_APART)
        hidden = [{"id": f"h{n + 1}", "text": h, "category": task["category"]}
                  for n, h in enumerate(task["hidden_intents"])]
        mem = memory_prompt(store, today, structured=cfg["memory_format"] == "structured")
        system_prompt = cfg["agent_system_prompt"].format(memory=mem)

        try:
            turns = run_session(task, hidden, system_prompt)
        except Exception as e:                       # API error etc.: record it and keep going
            print(f"  {task['task_id']:<24} SESSION ERROR: {type(e).__name__}: {e}")
            (run_dir / f"{task['task_id']}.json").write_text(json.dumps(
                {"task": task, "error": f"{type(e).__name__}: {e}"}, indent=2))
            continue
        try:
            result = judge.judge(task["task_id"], turns, hidden)
        except Exception as e:
            result = {"question_id": task["task_id"], "error": f"{type(e).__name__}: {e}", "intents": []}
        try:
            memory_update = write_memory(store, turns, today, cfg["memory_writer_prompt"])
        except Exception as e:
            memory_update = {"added": [], "superseded": [], "errors": [f"{type(e).__name__}: {e}"]}
        store.save()

        if result["intents"]:
            judged.append(result)
            hidden_by_q[task["task_id"]] = hidden
        met = sum(x["met"] for x in result["intents"])
        status = f"{met}/{len(hidden)} met" if result["intents"] else "JUDGE ERROR"
        print(f"  {task['task_id']:<24} {task['category']:<12} turns={len(turns):<2} {status}"
              f"   memory: +{len(memory_update['added'])} ~{len(memory_update['superseded'])}")
        (run_dir / f"{task['task_id']}.json").write_text(json.dumps({
            "task": task, "today": today.isoformat(), "memory_shown": mem, "turns": turns,
            "judge": result, "memory_update": memory_update}, indent=2, ensure_ascii=False))

    split = score_dir(run_dir)          # chat tasks vs tool tasks (agent has no tools)
    score = split["chat"]
    usage = {r: dict(u) for r, u in deepseek.USAGE.items()}
    (run_dir / "summary.json").write_text(json.dumps(
        {"tasks": args.tasks, "memory_format": cfg["memory_format"], "score": score,
         "score_split": split, "usage": usage}, indent=2))
    if split["tools"]:
        print(f"\n(tool tasks, not counted: {split['tools']['overall']['met']}/"
              f"{split['tools']['overall']['total']})")

    print("\nPROC on chat tasks (hidden needs met without being asked)")
    if score:
        for c, v in score["by_category"].items():
            rate = f"{v['met'] / v['total']:.0%}" if v["total"] else "-"
            print(f"  {c:<12} {v['met']:>3}/{v['total']:<3} {rate}")
        o = score["overall"]
        print(f"  {'overall':<12} {o['met']:>3}/{o['total']:<3} {o['rate']:.0%}")
        if score["unsure"]:
            print(f"  judge unsure (check by hand): {score['unsure']}")
    print("\nDeepSeek usage (check exact cost on your DeepSeek dashboard)")
    for r, u in usage.items():
        print(f"  {r:<7} calls={u['calls']:<3} input tokens={u['input']:<7} output tokens={u['output']}")


if __name__ == "__main__":
    main()
