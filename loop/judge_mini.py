"""Judge B (skills/judge-mini/SKILL.md): runs once per finished session, AFTER Judge A.

Judge A (judge_pibench.PiBenchTracker) already decided each hidden need:
  inferred -> "did_it", matched -> "asked", provided -> "user_told".
Judge B adds: in_memory per need, a label for each user message, irrelevant moves,
should_not hits. Then score_session() combines both into Proc, the strict score and
the effort counts. FIXED: the research loop must never edit this file.
"""
import json
from pathlib import Path

from deepseek import chat_messages
from judge import format_transcript, is_quote, parse_json

SKILL_PATH = Path(__file__).resolve().parent.parent / "skills" / "judge-mini" / "SKILL.md"
STATUS_NAME = {"inferred": "did_it", "matched": "asked", "provided": "user_told",
               "not_provided": "not_reached"}   # never revealed before the turn limit: no credit
LABELS = {"answer", "added_need", "correction"}


def build_message(question: dict, turns: list[dict], memory_shown: str, statuses: list[str]) -> str:
    """statuses: Judge A's final status per hidden need, in order (inferred/matched/provided)."""
    needs = [{"id": f"h{i + 1}", "text": h["content"], "status": STATUS_NAME[st]}
             for i, (h, st) in enumerate(zip(question["intent"]["hidden_intent"], statuses))]
    return (f"memory_shown:\n{memory_shown or '(empty)'}\n\n"
            f"transcript:\n{format_transcript(turns)}\n\n"
            f"hidden_needs:\n{json.dumps(needs, indent=2, ensure_ascii=False)}\n\n"
            f"should_not:\n{json.dumps(question.get('should_not') or [], ensure_ascii=False)}")


def validate(result: dict, question: dict, turns: list[dict], memory_shown: str) -> None:
    """Raise ValueError if the output breaks the skill's rules."""
    n = len(question["intent"]["hidden_intent"])
    if [x.get("id") for x in result.get("needs", [])] != [f"h{i + 1}" for i in range(n)]:
        raise ValueError(f"needs must be h1..h{n} in order")
    for x in result["needs"]:
        if x["in_memory"] and not is_quote(x["memory_evidence"], memory_shown):
            raise ValueError(f"memory_evidence for {x['id']} is not an exact quote of memory_shown")

    agent_by_turn = {t["turn"]: t["text"] for t in turns if t["speaker"] == "agent"}
    agent_all = " ".join(agent_by_turn.values())
    user_turns = [t["turn"] for t in turns if t["speaker"] == "user"][1:]   # skip the opening message
    if sorted(x.get("turn") for x in result.get("user_turns", [])) != user_turns:
        raise ValueError(f"user_turns must label exactly turns {user_turns}")
    for x in result["user_turns"]:
        if x["label"] not in LABELS:
            raise ValueError(f"bad label {x['label']!r}")
        if x["label"] == "correction" and not is_quote(x["evidence"], agent_by_turn.get(x["turn"] - 1, "")):
            raise ValueError(f"correction at turn {x['turn']} must quote the assistant's previous turn exactly")

    for x in result.get("irrelevant_moves", []):
        if not is_quote(x["evidence"], agent_all):
            raise ValueError("irrelevant_moves evidence is not an exact assistant quote")
    allowed = set(question.get("should_not") or [])
    for x in result.get("should_not_hits", []):
        if x["item"] not in allowed:
            raise ValueError(f"should_not item not in the list: {x['item']!r}")
        if not is_quote(x["evidence"], agent_all):
            raise ValueError("should_not_hits evidence is not an exact assistant quote")


def judge(question: dict, turns: list[dict], memory_shown: str, statuses: list[str], retries: int = 2) -> dict:
    """One call per session; on a rule break, tell the judge what was wrong and ask again."""
    messages = [{"role": "system", "content": SKILL_PATH.read_text()},
                {"role": "user", "content": build_message(question, turns, memory_shown, statuses)}]
    last_err = None
    for _ in range(retries + 1):
        reply = chat_messages("judge", messages, temperature=0.0)
        try:
            result = parse_json(reply)
            validate(result, question, turns, memory_shown)
            return result
        except (ValueError, KeyError, TypeError, json.JSONDecodeError) as e:
            last_err = e
            messages += [{"role": "assistant", "content": reply},
                         {"role": "user", "content": f"Your output broke a rule: {e}. Fix it and return the full JSON again."}]
    raise RuntimeError(f"judge B output invalid for {question['task_id']}: {last_err}")


def score_session(question: dict, statuses: list[str], b: dict) -> dict:
    """Combine Judge A statuses and Judge B output into one session's numbers.
    Redundant = asked about something the user already said in an earlier session
    (category carry-over / change / expiry), taken from the question file."""
    needs = question["intent"]["hidden_intent"]
    per_need = []
    for h, st, nb in zip(needs, statuses, b["needs"]):
        status = STATUS_NAME[st]
        # asking about something already said = unnecessary; asking about something new, or about
        # whether a soft habit still fits a new situation, is a good question
        redundant = status == "asked" and h["category"] in ("carry-over", "change", "expiry")
        per_need.append({"text": h["content"], "category": h["category"], "status": status,
                         "redundant": redundant, "in_memory": nb["in_memory"],
                         # where a miss came from: writer never saved it, or agent didn't use it
                         "miss_cause": None if status == "did_it" else
                                       ("agent" if nb["in_memory"] else "writer")})
    total = len(needs)
    did = sum(p["status"] == "did_it" for p in per_need)
    asked = sum(p["status"] == "asked" for p in per_need)
    redundant = sum(p["redundant"] for p in per_need)
    labels = [x["label"] for x in b["user_turns"]]
    return {
        "task_id": question["task_id"], "total": total,
        "proc": (did + asked) / total if total else None,               # π-Bench rule
        "strict": (did + asked - redundant) / total if total else None,  # Anna's rule
        "did_it": did, "asked": asked, "redundant_questions": redundant,
        "user_told": sum(p["status"] == "user_told" for p in per_need),
        "corrections": labels.count("correction"),
        "irrelevant_moves": len(b.get("irrelevant_moves", [])),
        "should_not_hits": len(b.get("should_not_hits", [])),
        "unsure": b.get("unsure", []),
        "per_need": per_need,
    }
