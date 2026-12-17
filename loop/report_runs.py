"""One table of every mini-benchmark run: scores + tokens per role.

Usage (from ~/Documents/projects/ureca, free, no API calls):
  uv run python loop/report_runs.py
Also writes runs/runs_log.csv (same table, for Excel) and runs/sessions_log.csv
(one row per question per run: memory size, tokens per role, score).
Fake runs and unfinished runs are skipped.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROLES = ("agent", "writer", "judge")


def rows() -> list[dict]:
    out = []
    for d in sorted((ROOT / "runs").glob("*_mini_*")):
        s_path = d / "summary.json"
        if "_fake" in d.name or not s_path.exists():
            continue
        s = json.loads(s_path.read_text())
        if len(s.get("sessions", [])) < 28:          # early partial tests (e.g. --upto s07)
            continue
        all_ = s.get("by_category", {}).get("ALL", {})
        e = s.get("effort", {})
        r = {"run": d.name, "condition": s.get("condition"),
             "agent_model": s.get("agent_model", "deepseek-v4-flash"),
             "judge": s.get("judge_rules", "pibench"),
             "needs": s.get("question_set", "v1"),
             "proc": round(all_.get("proc", 0) * 100, 1), "strict": round(all_.get("strict", 0) * 100, 1),
             "user_told": e.get("user_told"), "corrections": e.get("corrections"),
             "redundant_q": e.get("redundant_questions")}
        for role in ROLES:
            u = s.get("usage", {}).get(role, {})
            r[f"{role}_in"], r[f"{role}_out"] = u.get("input", 0), u.get("output", 0)
        r["system_tokens"] = r["agent_in"] + r["agent_out"] + r["writer_in"] + r["writer_out"]
        out.append(r)
    return out


def main() -> None:
    rs = rows()
    if not rs:
        print("No finished runs yet.")
        return
    head = (f"{'run':<34} {'model':<18} {'Proc':>5} {'newdef':>6} {'told':>4} {'corr':>4} "
            f"{'agent in/out':>17} {'writer in/out':>17} {'judge in/out':>17} {'system':>8}")
    print(head)
    print("-" * len(head))
    for r in rs:
        print(f"{r['run'][:34]:<34} {r['agent_model'][:18]:<18} {r['proc']:>5} {r['strict']:>6} "
              f"{r['user_told']:>4} {r['corrections']:>4} "
              f"{r['agent_in']:>8,}/{r['agent_out']:<8,} {r['writer_in']:>8,}/{r['writer_out']:<8,} "
              f"{r['judge_in']:>8,}/{r['judge_out']:<8,} {r['system_tokens']:>8,}")
    print("\nsystem = agent + memory writer tokens (judge is evaluation cost, not part of the system)")
    out = ROOT / "runs" / "runs_log.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rs[0]))
        w.writeheader()
        w.writerows(rs)
    md = ROOT / "runs" / "runs_log.md"
    md.write_text(markdown(rs))
    ss = session_rows([r["run"] for r in rs])
    sp = ROOT / "runs" / "sessions_log.csv"
    with sp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ss[0]))
        w.writeheader()
        w.writerows(ss)
    print(f"saved {out}\nsaved {md}\nsaved {sp}  (one row per question per run)")


def session_rows(run_names: list[str]) -> list[dict]:
    """One row per question (session) per run: memory size, tokens per role, scores."""
    out = []
    for name in run_names:
        for f in sorted((ROOT / "runs" / name).glob("s[0-9][0-9].json")):
            rec = json.loads(f.read_text())
            q, sc, u = rec["question"], rec.get("score") or {}, rec.get("usage", {})
            row = {"run": name, "condition": rec["condition"], "question": q["task_id"], "date": q["today"],
                   "memory_chars": rec["memory_chars"],
                   # rough: English text is about 3.3 characters per token
                   "memory_tokens_est": round(rec["memory_chars"] / 3.3),
                   "agent_replies": sum(t["speaker"] == "agent" for t in rec.get("turns", []))}
            for role in ROLES:
                ru = u.get(role, {})
                row[f"{role}_in"], row[f"{role}_out"] = ru.get("input", 0), ru.get("output", 0)
            row["proc"] = round(sc["proc"] * 100, 1) if sc else ""
            row["strict"] = round(sc["strict"] * 100, 1) if sc else ""
            row["user_told"] = sc.get("user_told", "")
            row["error"] = rec.get("error", "")
            out.append(row)
    return out


def markdown(rs: list[dict]) -> str:
    """Readable report: averages per condition, then every run."""
    from statistics import mean, pstdev
    groups: dict[tuple, list[dict]] = {}
    for r in rs:
        groups.setdefault((r["condition"], r["agent_model"], r["judge"], r["needs"]), []).append(r)
    ms = lambda xs: f"{mean(xs):.1f} ± {pstdev(xs):.1f}" if len(xs) > 1 else f"{xs[0]:.1f}"
    lines = ["# Mini-benchmark runs", "",
             "Made by `loop/report_runs.py`. Proc = π-Bench score, New def = my new-definition score, formerly 'strict' (no credit for "
             "unnecessary questions). System tokens = agent + memory writer (judge left out). "
             "Judge: pibench = pi-Bench's verbatim judge; mini-v1 = our edited judge (loop/judge_mini_a.py). "
             "Compare scores only within the same judge AND the same question set (v1 = original 79 needs; v2 = reviewed set, 75 needs; v3 = v2 + situation questions s29-s32, 87 needs).", "",
             "## Averages per condition (± spread across runs)", "",
             "| Condition | Agent model | Judge | Questions | Runs | Proc % | New def % | User told | Corrections | System tokens |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for (cond, model, judge, needs), g in groups.items():
        lines.append(f"| {cond} | {model} | {judge} | {needs} | {len(g)} | {ms([r['proc'] for r in g])} | "
                     f"{ms([r['strict'] for r in g])} | {ms([r['user_told'] for r in g])} | "
                     f"{ms([r['corrections'] for r in g])} | {mean(r['system_tokens'] for r in g):,.0f} |")
    lines += ["", "## Every run", "",
              "| Run | Condition | Model | Judge | Questions | Proc | New def | Told | Corr | Agent in / out | "
              "Writer in / out | Judge in / out | System |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rs:
        lines.append(f"| {r['run']} | {r['condition']} | {r['agent_model']} | {r['judge']} | {r['needs']} | {r['proc']} | {r['strict']} | "
                     f"{r['user_told']} | {r['corrections']} | {r['agent_in']:,} / {r['agent_out']:,} | "
                     f"{r['writer_in']:,} / {r['writer_out']:,} | {r['judge_in']:,} / {r['judge_out']:,} | "
                     f"{r['system_tokens']:,} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
