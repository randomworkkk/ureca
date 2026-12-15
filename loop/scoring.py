"""Totals and the stuck flag. Done in code, never by DeepSeek."""
from collections import defaultdict

CATEGORIES = ("carry-over", "change", "expiry")   # own questions; π-Bench uses independent / contextual


def score_round(judged: list[dict], hidden_by_question: dict[str, list[dict]]) -> dict:
    """judged: judge outputs, one per question.
    hidden_by_question: {question_id: [{id, text, category}, ...]}.
    Returns met/total per category plus overall, and the ids flagged unsure for human check."""
    met = defaultdict(int)
    total = defaultdict(int)
    unsure = []
    for result in judged:
        qid = result["question_id"]
        category = {h["id"]: h["category"] for h in hidden_by_question[qid]}
        for i in result["intents"]:
            c = category[i["id"]]
            total[c] += 1
            met[c] += int(i["met"])
            if i.get("unsure"):
                unsure.append((qid, i["id"]))
    cats = [c for c in CATEGORIES if c in total] + sorted(c for c in total if c not in CATEGORIES)
    by_cat = {c: {"met": met[c], "total": total[c]} for c in (cats or CATEGORIES)}
    overall_met, overall_total = sum(met.values()), sum(total.values())
    return {
        "by_category": by_cat,
        "overall": {"met": overall_met, "total": overall_total,
                    "rate": overall_met / overall_total if overall_total else 0.0},
        "unsure": unsure,
    }


PATIENCE = 5  # rounds in a row with no improvement before telling Anna


def stuck_message(overall_rates: list[float], patience: int = PATIENCE) -> str | None:
    """Return the notice to show Anna if stuck, else None. Print it and stop the loop."""
    if not is_stuck(overall_rates, patience):
        return None
    best = max(overall_rates[:-patience])
    return (f"STUCK: no improvement for {patience} rounds in a row "
            f"(best so far {best:.0%}, last {patience}: "
            f"{', '.join(f'{r:.0%}' for r in overall_rates[-patience:])}). "
            f"The researcher should write a stuck report instead of changing anything.")


def is_stuck(overall_rates: list[float], patience: int = PATIENCE) -> bool:
    """Stuck = the last `patience` rounds all failed to beat the best rate before them.
    overall_rates: one overall rate per round, oldest first."""
    if len(overall_rates) <= patience:
        return False
    best_before = max(overall_rates[:-patience])
    return all(r <= best_before for r in overall_rates[-patience:])
