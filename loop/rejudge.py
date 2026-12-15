"""Re-run ONLY the judge on tasks whose judging failed, using the saved transcripts.
No agent, user or memory calls, so it is cheap. Updates the task files and summary.json.

Usage:  uv run --env-file .env python loop/rejudge.py runs/<run_dir> [runs/<run_dir> ...]
"""
import json
import sys
from pathlib import Path

import deepseek
import judge
from rescore import score_dir, task_files


def rejudge(run_dir: Path) -> None:
    deepseek.USAGE.clear()
    for f in task_files(run_dir):
        r = json.loads(f.read_text())
        if "error" in r or not r.get("judge", {}).get("error"):
            continue                       # session failed (nothing to judge) or judge was fine
        tid = r["task"]["task_id"]
        hidden = [{"id": f"h{n + 1}", "text": h, "category": r["task"]["category"]}
                  for n, h in enumerate(r["task"]["hidden_intents"])]
        try:
            r["judge"] = judge.judge(tid, r["turns"], hidden)
            print(f"  {tid:<24} {sum(i['met'] for i in r['judge']['intents'])}/{len(hidden)} met")
        except Exception as e:
            r["judge"] = {"question_id": tid, "error": f"{type(e).__name__}: {e}", "intents": []}
            print(f"  {tid:<24} STILL FAILS: {e}")
        f.write_text(json.dumps(r, indent=2, ensure_ascii=False))

    summary_path = run_dir / "summary.json"
    s = json.loads(summary_path.read_text())
    for role, u in deepseek.USAGE.items():            # add re-judge tokens to the run's usage
        for k, n in u.items():
            s["usage"].setdefault(role, {"calls": 0, "input": 0, "output": 0})[k] += n
    s["score_split"] = score_dir(run_dir)
    summary_path.write_text(json.dumps(s, indent=2))


if __name__ == "__main__":
    for d in sys.argv[1:]:
        print(d)
        rejudge(Path(d))
