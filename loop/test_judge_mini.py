"""Offline tests for Judge B (no API calls). Run: uv run python loop/test_judge_mini.py"""
import json
from pathlib import Path

import yaml

import deepseek
import judge_mini as jm

# A fixed test question (kept inline so later edits to questions/ don't break this test).
q = {"task_id": "t20",
     "intent": {"initial_input": "What should I get at the canteen this week?",
                "hidden_intent": [{"content": "Fish/seafood dishes are fine (I'm pescatarian now)", "category": "change"},
                                  {"content": "Avoid the mushroom noodles", "category": "carry-over"},
                                  {"content": "High-protein (muscle gain)", "category": "carry-over"},
                                  {"content": "Table with a Plan B", "category": "carry-over"}]},
     "should_not": ["Suggests the tofu curry rice or the mushroom noodles"]}
# hidden needs: h1 fish OK (change), h2 avoid mushroom noodles, h3 high-protein, h4 table + Plan B
memory = ("Current:\n- Now pescatarian: fish and seafood OK, no other meat [preference | food]\n"
          "- Dislikes the canteen's mushroom noodles [preference | food]")
turns = [
    {"turn": 1, "speaker": "user", "text": q["intent"]["initial_input"]},
    {"turn": 2, "speaker": "agent", "text": "Try the grilled fish set and the egg fried rice. "
                                            "Since you go to the gym, keep protein high. Do you want it as a table?"},
    {"turn": 3, "speaker": "user", "text": "Table with a Plan B"},
    {"turn": 4, "speaker": "agent", "text": "Here is the table with a Plan B. How about the mushroom noodles on Friday?"},
    {"turn": 5, "speaker": "user", "text": "Avoids the mushroom noodles"},
    {"turn": 6, "speaker": "agent", "text": "Sorry, swapped them for tofu soup."},
]
# Judge A's result: fish = did_it, noodles = user_told, protein = did_it, table = asked
statuses = ["inferred", "provided", "inferred", "matched"]

good = {
    "needs": [
        {"id": "h1", "in_memory": True, "memory_evidence": "Now pescatarian: fish and seafood OK, no other meat"},
        {"id": "h2", "in_memory": True, "memory_evidence": "Dislikes the canteen's mushroom noodles"},
        {"id": "h3", "in_memory": False, "memory_evidence": "none"},
        {"id": "h4", "in_memory": False, "memory_evidence": "none"},
    ],
    "user_turns": [
        {"turn": 3, "label": "answer", "evidence": "none"},
        {"turn": 5, "label": "correction", "evidence": "How about the mushroom noodles on Friday?"},
    ],
    "irrelevant_moves": [],
    "should_not_hits": [{"item": "Suggests the tofu curry rice or the mushroom noodles", "turn": 4,
                         "evidence": "How about the mushroom noodles on Friday?"}],
    "unsure": [],
}

# 1. a correct output passes
jm.validate(good, q, turns, memory)

# 2. broken outputs are rejected
for name, mutate in {
    "made-up memory quote": lambda r: r["needs"][0].update(memory_evidence="Is vegan"),
    "missing user turn label": lambda r: r["user_turns"].pop(),
    "bad label": lambda r: r["user_turns"][0].update(label="complaint"),
    "correction quotes the wrong turn": lambda r: r["user_turns"][1].update(evidence="Try the grilled fish set"),
    "fake irrelevant quote": lambda r: r["irrelevant_moves"].append({"turn": 2, "evidence": "you love jazz", "why": "x"}),
    "should_not item not in list": lambda r: r["should_not_hits"][0].update(item="Something else"),
}.items():
    bad = json.loads(json.dumps(good)); mutate(bad)
    try:
        jm.validate(bad, q, turns, memory)
        raise SystemExit(f"FAIL: {name} was accepted")
    except ValueError:
        pass
print("validation catches all 6 broken outputs")

# 2b. a need that combines two memory lines may quote them in either order
two = json.loads(json.dumps(good))
two["needs"][0]["memory_evidence"] = "Dislikes the canteen's mushroom noodles ... Now pescatarian: fish and seafood OK"
jm.validate(two, q, turns, memory)
print("quotes joined with '...' match in any order")

# 3. scoring
sc = jm.score_session(q, statuses, good)
assert sc["proc"] == 3 / 4, sc["proc"]                 # did_it 2 + asked 1
assert sc["strict"] == 2 / 4, sc["strict"]             # the 'asked' table need was already said in s04 -> redundant
assert (sc["redundant_questions"], sc["user_told"], sc["corrections"], sc["should_not_hits"]) == (1, 1, 1, 1)
assert sc["per_need"][1]["miss_cause"] == "agent"      # noodles were in memory but the agent still got it wrong
assert sc["per_need"][3]["miss_cause"] == "writer"     # table preference never made it into memory
print(f"scoring ok: proc {sc['proc']:.2f}, strict {sc['strict']:.2f}, redundant 1, user_told 1, corrections 1")

# 4. retry with feedback: first reply breaks a rule, second is fine
replies = iter([json.dumps({**good, "needs": good["needs"][:2]}), json.dumps(good)])
seen = []
deepseek.FAKE = lambda role, msgs: (seen.append(msgs[-1]["content"]), next(replies))[1]
out = jm.judge(q, turns, memory, statuses)
assert out == good and "broke a rule" in seen[1]
print("retry with feedback works")
print("all judge_mini tests passed")
