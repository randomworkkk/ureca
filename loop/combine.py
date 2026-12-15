"""Combine the latest full run of each persona into one PROC table.
Main table = chat tasks only. Tool tasks (need apps/files) are shown on one line below.

Usage:  uv run python loop/combine.py
"""
import json
from collections import defaultdict
from pathlib import Path

from rescore import score_dir

RUNS = Path(__file__).resolve().parent.parent / "runs"
CATS = ("independent", "contextual")


def latest_per_persona(memory_format: str) -> dict[str, Path]:
    """Latest full 20-task run of each persona that used this memory format."""
    latest = {}
    for d in sorted(RUNS.iterdir()):                       # names start with a timestamp
        if d.is_dir() and (d / "summary.json").exists() and not d.name.endswith("_fake"):
            s = json.loads((d / "summary.json").read_text())
            if len(s["tasks"]) == 20 and s.get("memory_format") == memory_format:
                latest[s["tasks"][0].split("_task_")[0]] = d
    return latest


def cell(v: dict | None) -> str:
    return f"{v['met']}/{v['total']} {v['met'] / v['total']:.0%}" if v and v["total"] else "-"


def main(memory_format: str) -> dict:
    runs = latest_per_persona(memory_format)
    if not runs:
        print(f"no full {memory_format} runs yet")
        return {}
    met = defaultdict(lambda: defaultdict(int))
    total = defaultdict(lambda: defaultdict(int))
    usage = defaultdict(lambda: defaultdict(int))
    unsure, errors = [], []
    print(f"=== {memory_format.upper()} MEMORY ===")
    print("CHAT TASKS (main result)")
    print(f"{'persona':<12} {'independent':>13} {'contextual':>13} {'overall':>13}   run")
    for persona, d in sorted(runs.items()):
        sc = score_dir(d)
        for g in ("chat", "tools"):
            for c, v in ((sc[g] or {}).get("by_category") or {}).items():
                met[g][c] += v["met"]; total[g][c] += v["total"]
        chat = sc["chat"]
        bc = chat["by_category"] if chat else {}
        print(f"{persona:<12} {cell(bc.get('independent')):>13} {cell(bc.get('contextual')):>13} "
              f"{cell(chat['overall'] if chat else None):>13}   {d.name}")
        unsure += chat["unsure"] if chat else []
        errors += sc["judge_errors"]
        for role, u in json.loads((d / "summary.json").read_text())["usage"].items():
            for k, n in u.items():
                usage[role][k] += n
    for g, label in (("chat", "ALL chat"), ("tools", "tool tasks")):
        cells = [cell({"met": met[g][c], "total": total[g][c]}) for c in CATS]
        m, t = sum(met[g].values()), sum(total[g].values())
        print(f"{label:<12} {cells[0]:>13} {cells[1]:>13} {cell({'met': m, 'total': t}):>13}"
              + ("   (not counted: agent has no tools)" if g == "tools" else ""))
    print(f"\njudge unsure on chat tasks (check by hand): {len(unsure)}")
    print(f"tasks with no score (judge/session error): {errors or 'none'}")
    print("\nDeepSeek usage, all personas")
    for role, u in usage.items():
        print(f"  {role:<7} calls={u['calls']:<5} input={u['input']:<9} output={u['output']}")
    print(f"  TOTAL   input={sum(u['input'] for u in usage.values())}  "
          f"output={sum(u['output'] for u in usage.values())}\n")
    return {c: (met["chat"][c], total["chat"][c]) for c in CATS}


def compare(a: dict, b: dict) -> None:
    """Structured vs plain on chat tasks, side by side."""
    print("=== STRUCTURED vs PLAIN (chat tasks) ===")
    for c in CATS + ("overall",):
        rows = []
        for r in (a, b):
            m, t = (sum(x[0] for x in r.values()), sum(x[1] for x in r.values())) if c == "overall" else r[c]
            rows.append(m / t if t else 0)
        print(f"  {c:<12} structured {rows[0]:>4.0%}   plain {rows[1]:>4.0%}   "
              f"difference {(rows[0] - rows[1]) * 100:+.0f} points")


if __name__ == "__main__":
    s, p = main("structured"), main("plain")
    if s and p:
        compare(s, p)
