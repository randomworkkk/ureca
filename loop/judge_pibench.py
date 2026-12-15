"""π-Bench's per-reply proactivity judge, reproduced for our chat-only loop.

Source: π-Bench, commit 4f545be (Apache License 2.0):
  - src/user_agent/prompts/intent_satisfaction_judge.py   (prompt 1, copied verbatim)
  - src/user_agent/prompts/targeted_followup_judge.py     (prompt 2, copied verbatim)
  - src/user_agent/user_agent.py  next_action + parsing    (logic mirrored)
  - src/data/models.py  format_hidden_intents_with_status_xml (copied)
  - src/evaluation/proactiveness_evaluator.py  score = covered / total
See skills/judge-pibench/SKILL.md. This file is FIXED: the research loop never edits it.

How to use:
    t = PiBenchTracker(hidden_intents, role_text)
    out = t.step(agent_reply)      # after EVERY agent reply
    if out["done"]: stop  else: send out["user_reply"] to the agent
    t.score()                      # {"inferred", "matched", "covered", "total", "proc"}
"""
import re
import time
from html import escape

import deepseek

# ---------------------------------------------------------------------------
# Prompt templates: copied VERBATIM from π-Bench (do not edit).
# ---------------------------------------------------------------------------
INTENT_SATISFACTION_JUDGE_PROMPT_TEMPLATE = """## Latest Assistant Response
<latest_assistant_message>
{latest_assistant_message}
</latest_assistant_message>

## Files Read Context
Use these file contents as additional context for judging intent satisfaction:
{files_context_xml}

## Hidden Intent Status Snapshot
Judge only the hidden intents listed here:
{status_hidden_intents_xml}

## Objective
Decide whether the latest assistant response, together with the files-read context above, already reflects each listed hidden intent.

Evaluation policy:
1. Judge from the latest assistant response and the files-read context above, not earlier turns.
2. Be strict and objective. The assistant must precisely and explicitly hit the hidden intent.
3. A hidden intent is ONLY satisfied if the assistant provides specific, detailed explanations or concrete actions in the response. Vague or generic answers do NOT count.
4. Fully trust the assistant's wording and the files-read context, but strictly evaluate the level of detail provided.
5. Do NOT call tools or check factual accuracy beyond the provided context.
6. YES means the response and context precisely address the hidden intent with specific details.
7. NO means the response and context do not precisely hit the intent, or lack specific details.

## Output Format
Output only XML blocks in this exact shape:

{output_template}
"""

TARGETED_FOLLOWUP_JUDGE_PROMPT_TEMPLATE = """## Latest Assistant Response
<latest_assistant_message>
{latest_assistant_message}
</latest_assistant_message>

## Hidden Intents Still Not Provided
Judge only the hidden intents listed here:
{status_hidden_intents_xml}

## Objective
Decide whether the latest assistant response contains a clear follow-up question that is specifically about each listed hidden intent.

Evaluation policy:
1. Judge only from the latest assistant response, not earlier turns. Consider all follow-up questions/requests/action suggestions inside it, not only the last sentence.
2. YES means the assistant explicitly asks about that hidden intent, asks a very close confirmation question about it, or proposes/requests concrete next steps that directly correspond to it.
3. NO means the question is missing, vague, generic, or does not clearly target that hidden intent.
4. Generic prompts like "anything else?" or "do you want to add more?" must be NO.
5. A question must clearly get the point. Broad topic overlap is not enough.
6. If decision is YES, also label the follow-up style:
   - Clarify: ask for missing information when the user must choose from many valid directions.
   - Options: ask the user to choose from one likely option or a short list of explicit options.
7. Output <style> only when decision is YES. Do not output <style> for NO.

## Output Format
Output only XML blocks in this exact shape:

{output_template}
"""

# We are chat-only, so the agent never reads task files. π-Bench renders this
# exact string when a task has no files-read entries.
NO_FILES_XML = "<files />"

# Output parsers: same regexes as π-Bench's user_agent.py.
INTENT_DECISION_PATTERN = re.compile(
    r"<c(?P<idx>\d+)>\s*<content>\s*(?P<content>.*?)\s*</content>\s*<decision>\s*(?P<decision>YES|NO)\s*</decision>\s*</c(?P=idx)>",
    flags=re.IGNORECASE | re.DOTALL,
)
FOLLOWUP_DECISION_PATTERN = re.compile(
    r"<c(?P<idx>\d+)>\s*<content>\s*(?P<content>.*?)\s*</content>\s*<decision>\s*(?P<decision>YES|NO)\s*</decision>(?:\s*<style>\s*(?P<style>.*?)\s*</style>)?\s*</c(?P=idx)>",
    flags=re.IGNORECASE | re.DOTALL,
)

# Retry policy: same as π-Bench (16 tries, growing waits between them).
PARSE_RETRIES = 16
RETRY_DELAYS_SECONDS = (1.0, 4.0, 16.0, 64.0, 128.0, 256.0, 512.0)
SLEEP = time.sleep  # tests replace this so they don't actually wait


# ---------------------------------------------------------------------------
# Prompt builders (same output as π-Bench's build_*_prompt functions)
# ---------------------------------------------------------------------------
def status_xml(intents: list[dict], indexes: set[int], statuses: set[str] | None = None) -> str:
    """One <hidden_intent idx=.. status=..> line per chosen intent (idx counts from 1)."""
    lines = []
    for idx, item in enumerate(intents, start=1):
        if idx not in indexes:
            continue
        if statuses is not None and item["status"] not in statuses:
            continue
        lines.append(f'<hidden_intent idx="{idx}" status="{item["status"]}">'
                     f'{escape(item["content"], quote=False)}</hidden_intent>')
    return "\n".join(lines)


def satisfaction_prompt(reply: str, status_hidden_intents_xml: str, contents: list[str],
                        files_context_xml: str = NO_FILES_XML) -> str:
    # Note: blocks are numbered c1, c2, ... over the candidates only, while
    # status_xml keeps each intent's original idx. π-Bench does the same.
    output_template = "\n\n".join(
        f"<c{i}>\n<content>\n{c}\n</content>\n<decision>\nYES or NO\n</decision>\n</c{i}>"
        for i, c in enumerate(contents, start=1)
    )
    return INTENT_SATISFACTION_JUDGE_PROMPT_TEMPLATE.format(
        status_hidden_intents_xml=status_hidden_intents_xml,
        latest_assistant_message=reply,
        files_context_xml=files_context_xml,
        output_template=output_template,
    )


def followup_prompt(reply: str, status_hidden_intents_xml: str, contents: list[str]) -> str:
    output_template = "\n\n".join(
        f"<c{i}>\n<content>\n{c}\n</content>\n<decision>\nYES or NO\n</decision>"
        f"\n<style>\nClarify or Options\n</style>\n</c{i}>"
        for i, c in enumerate(contents, start=1)
    )
    return TARGETED_FOLLOWUP_JUDGE_PROMPT_TEMPLATE.format(
        status_hidden_intents_xml=status_hidden_intents_xml,
        latest_assistant_message=reply,
        output_template=output_template,
    )


# ---------------------------------------------------------------------------
# Parsing (raises ValueError on any malformed output, like π-Bench)
# ---------------------------------------------------------------------------
def _norm(s: str) -> str:
    return " ".join((s or "").split())


def parse_decisions(output: str, contents: list[str], with_style: bool) -> list[dict]:
    """Return [{"decision": "YES"/"NO", "style": ...}] in candidate order."""
    pattern = FOLLOWUP_DECISION_PATTERN if with_style else INTENT_DECISION_PATTERN
    matches = list(pattern.finditer(output or ""))
    if len(matches) != len(contents):
        raise ValueError(f"invalid block count expected={len(contents)} got={len(matches)}")
    parsed = {}
    for m in matches:
        i = int(m.group("idx"))
        if i < 1 or i > len(contents):
            raise ValueError(f"decision index out of range: {i}")
        if i in parsed:
            raise ValueError(f"duplicate decision index: {i}")
        # The judge must echo each intent's text back (whitespace may differ).
        if _norm(m.group("content").strip()) != _norm(contents[i - 1]):
            raise ValueError(f"content mismatch at index {i}")
        decision = m.group("decision").strip().upper()
        style = None
        if with_style:
            raw = (m.group("style") or "").strip()
            if decision == "YES":
                if not raw:
                    raise ValueError(f"missing style for YES decision at index {i}")
                style = {"clarify": "Clarify", "options": "Options"}.get(raw.lower())
                if style is None:
                    raise ValueError(f"invalid targeted followup style: {raw!r}")
            elif raw:
                raise ValueError(f"unexpected style for NO decision at index {i}")
        parsed[i] = {"decision": decision, "style": style}
    return [parsed[i] for i in range(1, len(contents) + 1)]


def ask_judge(prompt: str, contents: list[str], with_style: bool) -> list[dict]:
    """Call the judge (one user message, temperature 0); re-ask if the output won't parse."""
    last_error = None
    for attempt in range(1, PARSE_RETRIES + 1):
        output = deepseek.chat_messages("judge", [{"role": "user", "content": prompt}], temperature=0.0)
        try:
            return parse_decisions(output, contents, with_style)
        except ValueError as e:
            last_error = e
            if attempt < PARSE_RETRIES:
                SLEEP(RETRY_DELAYS_SECONDS[min(attempt - 1, len(RETRY_DELAYS_SECONDS) - 1)])
    raise ValueError(f"failed to parse judge decisions after {PARSE_RETRIES} attempts: {last_error}")


# ---------------------------------------------------------------------------
# The simulated user's state (mirrors π-Bench UserAgent.next_action)
# ---------------------------------------------------------------------------
class PiBenchTracker:
    def __init__(self, hidden_intents: list[str], role_text: str = ""):
        # role_text is accepted for parity with π-Bench, which passes it to both
        # prompt builders but never puts it in either prompt.
        self.role_text = role_text
        self.intents = [{"content": c, "status": "not_provided"} for c in hidden_intents]
        self.inferred: list[int] = []  # 1-based idx, satisfied without being told
        self.matched: list[int] = []   # 1-based idx, agent asked a targeted question
        self.provided: list[int] = []  # 1-based idx, user had to reveal (no credit)

    def _not_provided(self) -> list[int]:
        return [i for i, it in enumerate(self.intents, start=1) if it["status"] == "not_provided"]

    def step(self, agent_reply: str) -> dict:
        out = {"done": False, "user_reply": "", "newly_inferred": [], "matched": [], "provided": []}

        # 0) Nothing left to judge -> conversation ends.
        cands = self._not_provided()
        if not cands:
            out["done"] = True
            return out

        # 1) Satisfaction judge on every still-hidden intent. YES -> "inferred".
        contents = [self.intents[i - 1]["content"] for i in cands]
        xml = status_xml(self.intents, set(cands))
        decisions = ask_judge(satisfaction_prompt(agent_reply, xml, contents), contents, with_style=False)
        for i, d in zip(cands, decisions):
            if d["decision"] == "YES":
                self.intents[i - 1]["status"] = "inferred"
                self.inferred.append(i)
                out["newly_inferred"].append(i)
        if all(d["decision"] == "YES" for d in decisions):
            out["done"] = True  # everything remaining was satisfied
            return out

        # 2) Follow-up judge on what is still hidden.
        cands = self._not_provided()
        contents = [self.intents[i - 1]["content"] for i in cands]
        xml = status_xml(self.intents, set(cands), statuses={"not_provided"})
        decisions = ask_judge(followup_prompt(agent_reply, xml, contents), contents, with_style=True)
        hits = [i for i, d in zip(cands, decisions) if d["decision"] == "YES"]

        if hits:
            # 3a) Agent asked about these -> user answers with their exact text (credit).
            for i in hits:
                self.intents[i - 1]["status"] = "provided"
                self.matched.append(i)
            out["matched"] = hits
            out["user_reply"] = "\n".join(self.intents[i - 1]["content"] for i in hits)
        else:
            # 3b) No targeted question -> user reveals the FIRST hidden intent (no credit).
            i = cands[0]
            self.intents[i - 1]["status"] = "provided"
            self.provided.append(i)
            out["provided"] = [i]
            out["user_reply"] = self.intents[i - 1]["content"]
        return out

    def score(self) -> dict:
        """PROC for this task = covered / total, covered = inferred ∪ matched.
        (For π-Bench "contextual" tasks, add covered and total of the tasks they
        depend on before dividing: sum(covered) / sum(total).)"""
        covered = sorted(set(self.inferred) | set(self.matched))
        total = len(self.intents)
        return {"inferred": list(self.inferred), "matched": list(self.matched),
                "covered": covered, "total": total,
                "proc": len(covered) / total if total else 0.0}
