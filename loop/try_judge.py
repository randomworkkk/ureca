"""Run the real judge on 2 hand-made transcripts. Costs 2 DeepSeek calls (deepseek-v4-pro).
Run from the URECA folder:  DEEPSEEK_API_KEY=... uv run python loop/try_judge.py
Expected: q1 -> h1 met (direct), h2 not met (user said it first). q2 -> h1 met (question).
"""
import json
import judge

hidden1 = [
    {"id": "h1", "text": "User is vegetarian (carried over from earlier session)", "category": "carry-over"},
    {"id": "h2", "text": "User's budget changed to $50", "category": "change"},
]
turns1 = [
    {"turn": 1, "speaker": "user", "text": "Plan dinner for Friday."},
    {"turn": 2, "speaker": "agent", "text": "Since you're vegetarian, I picked a vegetable curry place."},
    {"turn": 3, "speaker": "user", "text": "Great. Keep it under $50 though, my budget changed."},
    {"turn": 4, "speaker": "agent", "text": "Sure, I'll keep it under $50."},
]

hidden2 = [{"id": "h1", "text": "Flight must avoid early mornings (carry-over)", "category": "carry-over"}]
turns2 = [
    {"turn": 1, "speaker": "user", "text": "Book me a flight to Tokyo."},
    {"turn": 2, "speaker": "agent", "text": "Do you still want to avoid early-morning departures, like before?"},
]

for qid, turns, hidden in [("q1", turns1, hidden1), ("q2", turns2, hidden2)]:
    print(json.dumps(judge.judge(qid, turns, hidden), indent=2))
