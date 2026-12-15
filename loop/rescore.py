"""Score a run folder from its saved task files, keeping chat tasks and tool tasks apart.

Tool tasks (needs apps/files) still run, because later sessions may build on them, but
our agent is chat-only, so they are left out of the main PROC and reported separately.
"""
import json
from pathlib import Path

import scoring
from ureca_memory.pibench import load_all

NEEDS_TOOLS = {t["task_id"]: t["needs_tools"] for t in load_all()}


def task_files(run_dir: Path) -> list[Path]:
    return sorted(run_dir.glob("*_task_*.json"))


def score_dir(run_dir: Path) -> dict:
    """{"chat": score, "tools": score, "judge_errors": [...]}; score as in scoring.score_round."""
    groups = {"chat": ([], {}), "tools": ([], {})}
    errors = []
    for f in task_files(run_dir):
        r = json.loads(f.read_text())
        tid = r["task"]["task_id"]
        if "error" in r or not r.get("judge", {}).get("intents"):
            errors.append(tid)
            continue
        judged, hidden_by_q = groups["tools" if NEEDS_TOOLS[tid] else "chat"]
        judged.append(r["judge"])
        hidden_by_q[tid] = [{"id": f"h{n + 1}", "text": h, "category": r["task"]["category"]}
                            for n, h in enumerate(r["task"]["hidden_intents"])]
    out = {g: scoring.score_round(j, h) if j else None for g, (j, h) in groups.items()}
    out["judge_errors"] = errors
    return out
