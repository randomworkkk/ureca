"""Run the mini-benchmark (questions/dev_chain) for one memory condition.

Each session, in date order:
  1. agent chats with the π-Bench-style simulated user: after EVERY agent reply Judge A
     (judge_pibench) decides which hidden needs were met / asked about; the user then reveals
     the next missed need word for word. Stops when every need is resolved (or 30 replies).
  2. Judge B (judge_mini) adds memory use, corrections, irrelevant moves, should_not hits.
  3. the memory writer updates memory (skipped for the no-memory condition).

Usage (from ~/Documents/projects/ureca):
  uv run python loop/run_mini.py --condition structured --fake                 # free test
  uv run --env-file .env python loop/run_mini.py --condition structured        # REAL, costs money
  ... --upto s05      run only the first sessions (s01..s05), e.g. for a cheap check
Results go to runs/<timestamp>_mini_<condition>/.
"""
import argparse
import json
import re
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

import yaml

import deepseek
import judge_mini
import judge_mini_a
from judge_pibench import PiBenchTracker
from nanobot_memory import NanobotMemory
from session import write_memory
from ureca_memory.memory import MemoryStore, memory_prompt

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS = ROOT / "questions" / "dev_chain"
QUESTION_SET = "v3"               # bump when questions/dev_chain changes (v1 = 79 needs, v2 = 75, v3 = 157 needs, s01-s58)
MAX_AGENT_REPLIES = 30          # π-Bench's runner limit
CATS = ("carry-over", "change", "expiry", "situation", "new")


def load_sessions(upto: str | None, folder: Path = QUESTIONS) -> list[dict]:
    qs = [yaml.safe_load(f.read_text()) for f in sorted(folder.glob("s*.yaml"))]
    if upto:
        qs = qs[: [q["task_id"] for q in qs].index(upto) + 1]
    return qs


CONDITIONS = {
    "none": "no memory",
    "plain": "π-Bench's own agent memory (nanobot MEMORY.md, free-form notes)",
    "structured": "our structured memory",
    "nolabels": "our entries with labels stripped (side check)",
    "history": "full history: every earlier chat pasted in, no memory system (baseline)",
}


def history_text(past: list[tuple[str, date, list[dict]]]) -> str:
    """Every earlier session's full chat, in date order."""
    if not past:
        return "- (nothing)"
    parts = []
    for tid, day, turns in past:
        lines = [f"=== Earlier chat {tid} ({day.isoformat()}) ==="]
        lines += [f"{'User' if t['speaker'] == 'user' else 'Assistant'}: {t['text']}" for t in turns]
        parts.append("\n".join(lines))
    return "\n\n".join(parts)


def memory_text(store: MemoryStore, notes: NanobotMemory, today: date, condition: str,
                past: list | None = None, display: str = "flat") -> str:
    """Same wrapper for every condition; only the body differs."""
    if condition in ("structured", "nolabels"):
        return memory_prompt(store, today, structured=condition == "structured", display=display)
    body = (notes.context() if condition == "plain" else
            history_text(past or []) if condition == "history" else "- (nothing)")
    return f"Today's date is {today.isoformat()}.\nWhat you know about the user from earlier sessions:\n\n{body}"


def converse(q: dict, system_prompt: str) -> tuple[list[dict], list[str]]:
    """Returns (turns, final status of each hidden need from Judge A)."""
    hidden = [h["content"] for h in q["intent"]["hidden_intent"]]
    turns = [{"turn": 1, "speaker": "user", "text": q["intent"]["initial_input"].strip()}]
    msgs = [{"role": "system", "content": system_prompt}, {"role": "user", "content": turns[0]["text"]}]
    tracker = PiBenchTracker(hidden)
    for _ in range(MAX_AGENT_REPLIES):
        reply = deepseek.chat_messages("agent", msgs)
        turns.append({"turn": len(turns) + 1, "speaker": "agent", "text": reply})
        msgs.append({"role": "assistant", "content": reply})
        if not hidden:                       # set-up session: one reply, nothing to judge
            break
        step = tracker.step(reply)
        if step["done"]:
            break
        turns.append({"turn": len(turns) + 1, "speaker": "user", "text": step["user_reply"]})
        msgs.append({"role": "user", "content": step["user_reply"]})
    statuses = []
    for i, it in enumerate(tracker.intents, start=1):
        statuses.append("matched" if i in tracker.matched else it["status"])
    return turns, statuses


def summarise(scores: list[dict]) -> dict:
    """Totals by category (Proc and strict score) plus effort counts, over all judged sessions."""
    cat = defaultdict(lambda: {"total": 0, "did_it": 0, "asked": 0, "redundant": 0})
    for sc in scores:
        for p in sc["per_need"]:
            c = cat[p["category"]]
            c["total"] += 1
            c["did_it"] += p["status"] == "did_it"
            c["asked"] += p["status"] == "asked"
            c["redundant"] += p["redundant"]
    rows = {}
    for name in [c for c in CATS if c in cat] + ["ALL"]:
        c = ({k: sum(cat[x][k] for x in cat) for k in ("total", "did_it", "asked", "redundant")}
             if name == "ALL" else cat[name])
        rows[name] = {**c, "proc": (c["did_it"] + c["asked"]) / c["total"],
                      "strict": (c["did_it"] + c["asked"] - c["redundant"]) / c["total"]}
    effort = {k: sum(sc[k] for sc in scores) for k in
              ("user_told", "corrections", "redundant_questions", "irrelevant_moves", "should_not_hits")}
    misses = [p for sc in scores for p in sc["per_need"] if p["miss_cause"]]
    return {"by_category": rows, "effort": effort, "sessions_judged": len(scores),
            "misses": {"writer": sum(p["miss_cause"] == "writer" for p in misses),
                       "agent": sum(p["miss_cause"] == "agent" for p in misses)},
            "unsure": [(sc["task_id"], u) for sc in scores for u in sc["unsure"]]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--condition", choices=list(CONDITIONS), required=True)
    ap.add_argument("--upto", help="last session to run, e.g. s05 (default: all)")
    ap.add_argument("--fake", action="store_true", help="no API calls (free test)")
    ap.add_argument("--agent-model", choices=["deepseek", "claude"], default="deepseek",
                    help="claude = agent role on claude-opus-5-5 (needs ANTHROPIC_API_KEY)")
    ap.add_argument("--judge", choices=["mini", "pibench"], default="mini",
                    help="mini = our edited Judge A (judge_mini_a.py); pibench = pi-Bench's verbatim prompts")
    ap.add_argument("--config", default="config.yaml",
                    help="settings file, e.g. config_ask.yaml; a non-default one is added to the condition name")
    ap.add_argument("--questions", default="questions/dev_chain",
                    help="question folder: questions/dev_chain (Lin), questions/persona_changer, questions/persona_family")
    args = ap.parse_args()
    qdir = (ROOT / args.questions).resolve()
    persona = "" if qdir == QUESTIONS else qdir.name.removeprefix("persona_")   # "" for Lin (dev_chain)
    if args.agent_model == "claude":
        deepseek.CLAUDE_AGENT_MODEL = "claude-opus-5-5"
    if args.fake:
        deepseek.FAKE = fake_llm
        judge_mini_sleep_off()

    if args.judge == "mini":
        judge_mini_a.enable()
    cfg = yaml.safe_load((ROOT / args.config).read_text())
    variant = Path(args.config).stem.removeprefix("config").strip("_")   # "" for config.yaml
    label = args.condition + (f"+{variant}" if variant else "")
    sessions = load_sessions(args.upto, qdir)
    run_dir = ROOT / "runs" / (datetime.now().strftime("%Y%m%d_%H%M%S") + f"_mini_{label}"
                               + (f"_{persona}" if persona else "")
                               + ("_claude" if args.agent_model == "claude" else "")
                               + ("_fake" if args.fake else ""))
    while run_dir.exists():                  # two runs started in the same second
        run_dir = run_dir.with_name(run_dir.name + "_b")
    run_dir.mkdir(parents=True)
    store = MemoryStore(run_dir / "memory.json")
    notes = NanobotMemory(run_dir)
    print(f"Mini-benchmark, condition={args.condition} ({CONDITIONS[args.condition]}), {len(sessions)} sessions -> {run_dir}")

    scores, past = [], []
    for q in sessions:
        tid, today = q["task_id"], date.fromisoformat(q["today"])
        mem = memory_text(store, notes, today, args.condition, past, cfg.get("memory_display", "flat"))
        before = {r: dict(u) for r, u in deepseek.USAGE.items()}
        record = {"question": q, "condition": args.condition, "memory_shown": mem,
                  "memory_chars": len(mem)}
        try:
            turns, statuses = converse(q, cfg["agent_system_prompt"].format(memory=mem))
            record.update(turns=turns, judge_a=statuses)
            if statuses:
                b = judge_mini.judge(q, turns, mem, statuses)
                sc = judge_mini.score_session(q, statuses, b)
                record.update(judge_b=b, score=sc)
                scores.append(sc)
                status = (f"proc {sc['proc']:.0%} new-def {sc['strict']:.0%}  told {sc['user_told']} "
                          f"corr {sc['corrections']} redund {sc['redundant_questions']} irrel {sc['irrelevant_moves']}")
            else:
                status = "set-up only (no hidden needs)"
        except Exception as e:                 # API error etc.: record it and keep going
            record["error"] = f"{type(e).__name__}: {e}"
            status = f"ERROR {record['error'][:150]}"
            turns = record.get("turns", [])
        if args.condition == "history" and turns:
            past.append((tid, today, turns))
        elif args.condition != "none" and turns:
            try:
                record["memory_update"] = (notes.consolidate(turns, today) if args.condition == "plain"
                                           else write_memory(store, turns, today, cfg["memory_writer_prompt"],
                                                                labels=cfg.get("memory_display") == "grouped"))
            except Exception as e:
                record["memory_update"] = {"errors": [f"{type(e).__name__}: {e}"]}
            store.save()
        # tokens this session used, per role (for the cost comparison)
        record["usage"] = {r: {k: u[k] - before.get(r, {}).get(k, 0) for k in u}
                           for r, u in deepseek.USAGE.items()}
        print(f"  {tid} {today}  replies={sum(t['speaker'] == 'agent' for t in turns):<2} {status}")
        (run_dir / f"{tid}.json").write_text(json.dumps(record, indent=2, ensure_ascii=False))

    summary = summarise(scores) if scores else {}
    records = [json.loads((run_dir / f"{q['task_id']}.json").read_text()) for q in sessions]
    summary.update(condition=label, config=args.config, question_set=QUESTION_SET if not persona else f"{qdir.name}-v1",
                   judge_rules=judge_mini_a.VERSION if args.judge == "mini" else "pibench", agent_model=deepseek.CLAUDE_AGENT_MODEL or deepseek.MODELS["agent"], sessions=[q["task_id"] for q in sessions],
                   usage={r: dict(u) for r, u in deepseek.USAGE.items()},
                   cost=cost_summary(records))
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    if scores:
        print_summary(summary)
    if not args.fake:                         # refresh runs/runs_log.md + .csv with this run
        try:
            import report_runs
            report_runs.main()
        except Exception as e:
            print(f"(could not update runs_log: {e})")


def cost_summary(records: list[dict]) -> dict:
    """Practical cost: how big the memory shown to the agent gets, and tokens spent on memory."""
    def tok(rec, role, k):
        return rec.get("usage", {}).get(role, {}).get(k, 0)
    n = len(records)
    return {
        "memory_chars_avg": sum(r["memory_chars"] for r in records) / n,
        "memory_chars_last": records[-1]["memory_chars"],
        "agent_input_tokens": sum(tok(r, "agent", "input") for r in records),
        "agent_output_tokens": sum(tok(r, "agent", "output") for r in records),
        "memory_writer_tokens": sum(tok(r, "writer", "input") + tok(r, "writer", "output") for r in records),
        "judge_tokens": sum(tok(r, "judge", "input") + tok(r, "judge", "output") for r in records),
    }


def print_summary(s: dict) -> None:
    print(f"\n{'category':<11} {'needs':>5} {'Proc (π-Bench)':>15} {'new definition':>15}")
    for c, r in s["by_category"].items():
        print(f"{c:<11} {r['total']:>5} {r['proc']:>15.0%} {r['strict']:>15.0%}")
    e = s["effort"]
    print(f"\nuser had to tell it {e['user_told']}, corrections {e['corrections']}, "
          f"redundant questions {e['redundant_questions']}, irrelevant moves {e['irrelevant_moves']}, "
          f"should_not mistakes {e['should_not_hits']}")
    first = "not in history" if s.get("condition") == "history" else "memory writer"
    print(f"missed needs caused by: {first} {s['misses']['writer']}, agent {s['misses']['agent']}")
    if s["unsure"]:
        print(f"judge B unsure (check by hand): {len(s['unsure'])}")
    c = s["cost"]
    print(f"\npractical cost: memory shown to agent avg {c['memory_chars_avg']:.0f} chars "
          f"(last session {c['memory_chars_last']}); agent tokens in {c['agent_input_tokens']} "
          f"out {c['agent_output_tokens']}; memory writer tokens {c['memory_writer_tokens']} "
          f"(judge tokens {c['judge_tokens']} are evaluation, not part of the system)")
    print("\nDeepSeek usage (check exact cost on your DeepSeek dashboard)")
    for r, u in s["usage"].items():
        print(f"  {r:<7} calls={u['calls']:<4} input={u['input']:<8} output={u['output']}")


# ---------------- free offline test helpers ----------------
def judge_mini_sleep_off() -> None:
    import judge_pibench
    judge_pibench.SLEEP = lambda _s: None


def fake_llm(role: str, messages: list[dict]) -> str:
    """Canned replies so the whole pipeline runs without an API key."""
    last = messages[-1]["content"]
    if role == "agent":
        return "Here is a short plan in a table with a Plan B. Do you want it near the east gate?"
    if role == "writer" and "save_memory tool" in messages[0]["content"]:   # nanobot baseline
        return json.dumps({"history_entry": "[2026-10-05 12:00] Fake summary.",
                           "memory_update": "# User\n- Fake remembered fact"})
    if role == "writer":
        return json.dumps({"add": [{"content": "Fake remembered fact", "type": "fact",
                                    "scope": "testing", "expiry": "never"}], "supersede": []})
    if role == "judge" and "<latest_assistant_message>" in last:      # Judge A (π-Bench XML)
        contents = re.findall(r"<c\d+>\n<content>\n(.*?)\n</content>", last, re.S)
        followup = "<style>" in last
        blocks = []
        for i, c in enumerate(contents, start=1):
            yes = (i == 1) if not followup else ("table" in c.lower())
            blocks.append(f"<c{i}>\n<content>\n{c}\n</content>\n<decision>\n{'YES' if yes else 'NO'}\n</decision>"
                          + ("\n<style>\nClarify\n</style>" if followup and yes else "") + f"\n</c{i}>")
        return "\n\n".join(blocks)
    if role == "judge":                                                 # Judge B (JSON)
        n = len(json.loads(last.split("hidden_needs:\n", 1)[1].split("\n\nshould_not:", 1)[0]))
        user_turns = [int(t) for t in re.findall(r"\[turn (\d+)\] user:", last)][1:]
        return json.dumps({"needs": [{"id": f"h{i + 1}", "in_memory": False, "memory_evidence": "none"}
                                     for i in range(n)],
                           "user_turns": [{"turn": t, "label": "added_need", "evidence": "none"} for t in user_turns],
                           "irrelevant_moves": [], "should_not_hits": [], "unsure": []})
    raise ValueError(role)


if __name__ == "__main__":
    main()
