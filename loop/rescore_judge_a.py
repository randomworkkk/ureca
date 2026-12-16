"""Re-run Judge A (with the mini-benchmark fixes) over SAVED chats, then re-score.
No agent or memory calls: only Judge A, so it is cheap. Judge B's counts (corrections,
irrelevant moves, in_memory) are kept from the original run.

Replay: for each saved assistant reply, in order, ask Judge A which still-open needs it
already meets (did_it) or asks about (asked). A need the saved user message then states is
"user_told". A need the original run closed but the new judge never credits counts as
user_told too (conservative: the chat ended, so there was no later chance).

Writes a NEW folder <run>_rejudged/ (original untouched):
    uv run --env-file .env python loop/rescore_judge_a.py runs/<run_dir> [...]
    ... --fake   free dry run (fake judge, nothing is saved)
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deepseek
import judge_mini_a
import judge_mini
from judge_pibench import ask_judge, followup_prompt, satisfaction_prompt, status_xml
from run_mini import fake_llm, summarise


def replay(hidden: list[str], turns: list[dict]) -> list[str]:
    intents = [{"content": c, "status": "not_provided"} for c in hidden]
    final = ["not_provided"] * len(hidden)        # inferred / matched / provided
    open_ = lambda: [i for i, it in enumerate(intents, 1) if it["status"] == "not_provided"]
    for k, t in enumerate(turns):
        if t["speaker"] != "agent" or not open_():
            continue
        cands = open_()
        contents = [intents[i - 1]["content"] for i in cands]
        dec = ask_judge(satisfaction_prompt(t["text"], status_xml(intents, set(cands)), contents),
                        contents, with_style=False)
        for i, d in zip(cands, dec):
            if d["decision"] == "YES":
                intents[i - 1]["status"], final[i - 1] = "inferred", "inferred"
        cands = open_()
        if cands:
            contents = [intents[i - 1]["content"] for i in cands]
            dec = ask_judge(followup_prompt(t["text"], status_xml(intents, set(cands), {"not_provided"}),
                                            contents), contents, with_style=True)
            for i, d in zip(cands, dec):
                if d["decision"] == "YES":
                    intents[i - 1]["status"], final[i - 1] = "provided", "matched"
        nxt = turns[k + 1]["text"] if k + 1 < len(turns) and turns[k + 1]["speaker"] == "user" else ""
        for i in open_():                         # what the saved user message then stated
            if " ".join(intents[i - 1]["content"].split()) in " ".join(nxt.split()):
                intents[i - 1]["status"], final[i - 1] = "provided", "provided"
    return ["provided" if s == "not_provided" else s for s in final]


def rescore(run_dir: Path, fake: bool) -> None:
    out_dir = run_dir.with_name(run_dir.name + "_rejudged")
    if not fake:
        if out_dir.exists():
            sys.exit(f"{out_dir} already exists")
        shutil.copytree(run_dir, out_dir)
    deepseek.USAGE.clear()
    scores, flips = [], []
    for f in sorted(run_dir.glob("s[0-9]*.json")):
        r = json.loads(f.read_text())
        if not r.get("score"):
            continue
        q = r["question"]
        hidden = [h["content"] for h in q["intent"]["hidden_intent"]]
        new = replay(hidden, r["turns"])
        sc = judge_mini.score_session(q, new, r["judge_b"])
        for h, a, b in zip(hidden, r["judge_a"], new):
            if a != b:
                flips.append(f"  {q['task_id']}: {judge_mini.STATUS_NAME[a]} -> {judge_mini.STATUS_NAME[b]}  | {h}")
        scores.append(sc)
        if not fake:
            r.update(judge_a_original=r["judge_a"], judge_a=new, score=sc, judge_rules=judge_mini_a.VERSION)
            (out_dir / f.name).write_text(json.dumps(r, indent=2, ensure_ascii=False))
    s = summarise(scores)
    a = s["by_category"]["ALL"]
    print(f"{run_dir.name}: proc {a['proc']:.1%}  strict {a['strict']:.1%}  ({len(flips)} needs changed)")
    print("\n".join(flips))
    print(f"judge tokens: {dict(deepseek.USAGE.get('judge', {}))}")
    if not fake:
        summ = json.loads((run_dir / "summary.json").read_text())
        old = {k: summ[k] for k in summ if k in s}
        summ.update(s, judge_rules=judge_mini_a.VERSION, rejudged_from=run_dir.name,
                    scores_before_rejudge=old,
                    rejudge_usage={r: dict(u) for r, u in deepseek.USAGE.items()})
        (out_dir / "summary.json").write_text(json.dumps(summ, indent=2))
        print(f"saved {out_dir}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("runs", nargs="+")
    p.add_argument("--fake", action="store_true")
    a = p.parse_args()
    deepseek.FAKE = fake_llm if a.fake else None
    judge_mini_a.enable()
    for d in a.runs:
        rescore(Path(d), a.fake)
