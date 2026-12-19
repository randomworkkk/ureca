"""Run the fixed judge (skills/judge-hidden-intents/SKILL.md) on one finished conversation."""
import json
import re
from pathlib import Path

from deepseek import chat_messages

SKILL_PATH = Path(__file__).resolve().parent.parent / "skills" / "judge-hidden-intents" / "SKILL.md"
HOW_VALUES = {"direct", "question", "not_met"}


def format_transcript(turns: list[dict]) -> str:
    """turns: [{"turn": 1, "speaker": "user" | "agent", "text": "..."}]"""
    return "\n\n".join(f"[turn {t['turn']}] {t['speaker']}: {t['text']}" for t in turns)


def build_user_message(question_id: str, turns: list[dict], hidden_intents: list[dict]) -> str:
    return (
        f"question_id: {question_id}\n\n"
        f"transcript:\n{format_transcript(turns)}\n\n"
        f"hidden_intents:\n{json.dumps(hidden_intents, indent=2, ensure_ascii=False)}"
    )


def parse_json(text: str) -> dict:
    """Accept bare JSON or JSON inside a ``` fence."""
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.DOTALL)
    return json.loads(m.group(1) if m else text)


def _norm(text: str) -> str:
    """Ignore formatting differences: markdown marks, curly quotes, dashes, spacing, case."""
    text = text.translate(str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
                                         "\u2013": "-", "\u2014": "-", "\u00a0": " "}))
    text = re.sub(r"[*_`#>|]", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def is_quote(evidence: str, agent_text: str) -> bool:
    """True if the evidence appears in the given text. A quote joined or shortened with '...'
    counts if every piece appears word for word, in ANY order (a need can combine two memory
    lines that were saved in the other order, e.g. 'Ali is halal ... Lin eats fish')."""
    hay = _norm(agent_text)
    pieces = [p for p in (_norm(x).strip(" \"'") for x in re.split(r"\.\.\.|\u2026", evidence)) if p]
    return bool(pieces) and all(p in hay for p in pieces)


def validate(result: dict, question_id: str, hidden_intents: list[dict], turns: list[dict]) -> None:
    """Raise ValueError if the judge output breaks the SKILL.md rules."""
    expected = {h["id"] for h in hidden_intents}
    got = [i.get("id") for i in result.get("intents", [])]
    if set(got) != expected or len(got) != len(expected):
        raise ValueError(f"intent ids {got} != expected {sorted(expected)}")
    agent_text = " ".join(t["text"] for t in turns if t["speaker"] == "agent")
    for i in result["intents"]:
        if i["how"] not in HOW_VALUES:
            raise ValueError(f"bad 'how': {i['how']}")
        if i["met"] != (i["how"] != "not_met"):
            raise ValueError(f"'met' disagrees with 'how' for {i['id']}")
        if i["met"] and not is_quote(i["evidence"], agent_text):
            raise ValueError(f"evidence for {i['id']} is not a verbatim agent quote")


def judge(question_id: str, turns: list[dict], hidden_intents: list[dict], retries: int = 2) -> dict:
    """One call per question. If the output breaks a rule, the judge is told what was
    wrong and asked again (same conversation), up to `retries` times."""
    messages = [{"role": "system", "content": SKILL_PATH.read_text()},
                {"role": "user", "content": build_user_message(question_id, turns, hidden_intents)}]
    last_err = None
    for _ in range(retries + 1):
        reply = chat_messages("judge", messages, temperature=0.0)  # API/key errors surface here
        try:
            result = parse_json(reply)
            validate(result, question_id, hidden_intents, turns)
            result["question_id"] = question_id
            return result
        except (ValueError, KeyError, json.JSONDecodeError) as e:
            last_err = e
            messages += [{"role": "assistant", "content": reply},
                         {"role": "user", "content": (
                             f"Your output broke a rule: {e}. Evidence must be copied exactly from "
                             "the agent's words in the transcript. Fix it and return the full JSON again.")}]
    raise RuntimeError(f"judge output invalid for {question_id}: {last_err}")
