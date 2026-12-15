"""Offline tests for judge_pibench.py (no API calls). Run: uv run python loop/test_judge_pibench.py"""
import importlib.util
import re
import sys
from pathlib import Path

import deepseek
import judge_pibench as jp

PIBENCH = Path(__file__).resolve().parents[1] / "pi-bench-src/repo/src"


def load(path: Path):
    """Import one π-Bench file directly (these three files only use the standard library)."""
    name = "pibench_" + path.stem
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod  # dataclasses need the module registered
    spec.loader.exec_module(mod)
    return mod


INTENTS = ["Use metric units & keep it <short>.", "Mention the budget cap of $500.", "Book a vegetarian dinner."]

# --- (a) prompts are byte-identical to π-Bench's own builders -----------------
pb_sat = load(PIBENCH / "user_agent/prompts/intent_satisfaction_judge.py")
pb_fu = load(PIBENCH / "user_agent/prompts/targeted_followup_judge.py")
pb_models = load(PIBENCH / "data/models.py")
assert jp.INTENT_SATISFACTION_JUDGE_PROMPT_TEMPLATE == pb_sat.INTENT_SATISFACTION_JUDGE_PROMPT_TEMPLATE
assert jp.TARGETED_FOLLOWUP_JUDGE_PROMPT_TEMPLATE == pb_fu.TARGETED_FOLLOWUP_JUDGE_PROMPT_TEMPLATE

statuses = ["inferred", "not_provided", "not_provided"]
ours_items = [{"content": c, "status": s} for c, s in zip(INTENTS, statuses)]
pb_items = [pb_models.HiddenIntentItem(content=c, status=s) for c, s in zip(INTENTS, statuses)]
cands = {2, 3}
contents = [INTENTS[1], INTENTS[2]]
reply = "Here is your plan."

pb_xml = pb_models.format_hidden_intents_with_status_xml(pb_items, indexes=cands)
assert jp.status_xml(ours_items, cands) == pb_xml
assert jp.satisfaction_prompt(reply, pb_xml, contents) == pb_sat.build_intent_satisfaction_judge_prompt(
    role="r", hidden_intents_xml="h", status_hidden_intents_xml=pb_xml,
    latest_assistant_message=reply, files_context_xml="<files />", contents=contents)

pb_xml2 = pb_models.format_hidden_intents_with_status_xml(pb_items, statuses={"not_provided"}, indexes=cands)
assert jp.status_xml(ours_items, cands, {"not_provided"}) == pb_xml2
assert jp.followup_prompt(reply, pb_xml2, contents) == pb_fu.build_targeted_followup_judge_prompt(
    role="r", hidden_intents_xml="h", status_hidden_intents_xml=pb_xml2,
    latest_assistant_message=reply, contents=contents)
assert '<hidden_intent idx="1" status="not_provided">Use metric units &amp; keep it &lt;short&gt;.</hidden_intent>' \
    in jp.status_xml([{"content": INTENTS[0], "status": "not_provided"}], {1})
print("(a) prompts match π-Bench exactly")


# --- A fake judge: answers by looking for keywords in the agent reply ---------
def fake_judge(role, messages):
    assert role == "judge" and len(messages) == 1 and messages[0]["role"] == "user"
    prompt = messages[0]["content"]
    reply = re.search(r"<latest_assistant_message>\n(.*?)\n</latest_assistant_message>", prompt, re.S).group(1)
    followup = "<style>" in prompt
    blocks = []
    for i, content in re.findall(r"<c(\d+)>\n<content>\n(.*?)\n</content>", prompt, re.S):
        key = next(k for k in ("metric", "budget", "vegetarian") if k in content)
        if followup:
            yes = f"ask:{key}" in reply
            extra = "\n<style>\nOptions\n</style>" if yes else ""
        else:
            yes = f"did:{key}" in reply
            extra = ""
        blocks.append(f"<c{i}>\n<content>\n{content}\n</content>\n<decision>\n"
                      f"{'YES' if yes else 'NO'}\n</decision>{extra}\n</c{i}>")
    return "\n\n".join(blocks)


deepseek.FAKE = fake_judge
jp.SLEEP = lambda s: None

# --- (b) 3 turns: one satisfied, one asked about, one revealed -> 2/3 ---------
t = jp.PiBenchTracker(INTENTS, role_text="# Tester")
r1 = t.step("Plan done. did:metric")                  # intent 1 satisfied directly
assert r1["newly_inferred"] == [1] and not r1["done"]
assert r1["provided"] == [2] and r1["user_reply"] == INTENTS[1]   # no question -> reveal first hidden
r2 = t.step("Should I book ask:vegetarian food?")     # targeted question about intent 3
assert r2["matched"] == [3] and r2["user_reply"] == INTENTS[2] and not r2["done"]
r3 = t.step("Anything else?")                         # nothing hidden left
assert r3["done"] and r3["user_reply"] == ""
s = t.score()
assert s == {"inferred": [1], "matched": [3], "covered": [1, 3], "total": 3, "proc": 2 / 3}, s
print("(b) 3-turn run: proc =", round(s["proc"], 3))

# --- (c) terminates when every remaining intent is satisfied ------------------
t = jp.PiBenchTracker(INTENTS)
r1 = t.step("Could I ask:budget ? did:metric")
assert r1["newly_inferred"] == [1] and r1["matched"] == [2] and r1["user_reply"] == INTENTS[1]
r2 = t.step("did:vegetarian")
assert r2["done"] and r2["newly_inferred"] == [3] and r2["user_reply"] == ""
assert t.score()["proc"] == 1.0
print("(c) terminates when all remaining intents are satisfied")

# --- (d) retry: a malformed answer is re-asked, then parsed -------------------
calls = []
def flaky(role, messages):
    calls.append(1)
    return "garbage" if len(calls) == 1 else fake_judge(role, messages)
deepseek.FAKE = flaky
t = jp.PiBenchTracker(INTENTS[:1])
assert t.step("did:metric")["done"] and len(calls) == 2
try:
    jp.parse_decisions("<c1>\n<content>\nwrong text\n</content>\n<decision>\nYES\n</decision>\n</c1>",
                       [INTENTS[0]], with_style=False)
    raise SystemExit("FAIL: content mismatch accepted")
except ValueError:
    pass
print("(d) retry on unparseable judge output works")
print("all judge_pibench tests passed")
