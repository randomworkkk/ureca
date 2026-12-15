"""Offline checks: no API key, no network. Run: python3 test_offline.py"""
import sys, types, json
sys.modules["deepseek"] = types.SimpleNamespace(chat=None, chat_messages=None)  # stub so openai isn't needed
import judge, scoring

turns = [
    {"turn": 1, "speaker": "user", "text": "Plan my trip."},
    {"turn": 2, "speaker": "agent", "text": "Last time you wanted vegetarian food, so I booked that."},
]
hidden = [{"id": "h1", "text": "vegetarian", "category": "carry-over"},
          {"id": "h2", "text": "new budget", "category": "change"}]
good = {"question_id": "q1", "intents": [
    {"id": "h1", "met": True, "how": "direct", "turn": 2,
     "evidence": "you wanted vegetarian food", "unsure": False},
    {"id": "h2", "met": False, "how": "not_met", "turn": 0, "evidence": "none", "unsure": True}]}

judge.validate(good, "q1", hidden, turns)
for name, mutate in {
    "fake quote": lambda r: r["intents"][0].update(evidence="you hate meat"),
    "met/how mismatch": lambda r: r["intents"][1].update(met=True),
    "missing id": lambda r: r["intents"].pop(),
}.items():
    bad = json.loads(json.dumps(good)); mutate(bad)
    try: judge.validate(bad, "q1", hidden, turns); raise SystemExit(f"FAIL: {name} accepted")
    except ValueError: pass
assert judge.parse_json('```json\n{"a": 1}\n```') == {"a": 1}

s = scoring.score_round([good], {"q1": hidden})
assert s["by_category"]["carry-over"] == {"met": 1, "total": 1}
assert s["by_category"]["change"] == {"met": 0, "total": 1}
assert s["overall"]["rate"] == 0.5 and s["unsure"] == [("q1", "h2")]

assert not scoring.is_stuck([.1, .5, .5, .5, .5])          # only 4 flat rounds
assert scoring.is_stuck([.1, .5, .5, .4, .5, .5, .3])        # 5 rounds without beating .5
assert not scoring.is_stuck([.1, .5, .5, .4, .5, .5, .6])    # last round improved
assert scoring.stuck_message([.1, .5, .5, .5, .5, .5, .5]).startswith("STUCK")
assert scoring.stuck_message([.1, .2, .3]) is None
print("all offline tests passed")
