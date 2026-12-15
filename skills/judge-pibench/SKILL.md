---
name: judge-pibench
description: Reproduces π-Bench's own per-reply proactivity judging (intent-satisfaction judge + targeted-follow-up judge) and its PROC score, so our numbers are comparable with π-Bench. This judge is FIXED - the auto research loop must never edit it (or loop/judge_pibench.py).
---

# Judge: π-Bench proactivity (reproduction)

Code: `loop/judge_pibench.py` (`PiBenchTracker`). Tests: `uv run python loop/test_judge_pibench.py`.

Source: π-Bench, commit `4f545be`, licensed under the Apache License 2.0
(see `LICENSE` in the π-Bench repository). The two prompt templates below and the
output regexes are copied verbatim from π-Bench; the control flow is re-implemented
from `src/user_agent/user_agent.py` (`UserAgent.next_action`). Credit: the π-Bench authors.

## When it runs

After **every** agent reply, during the conversation (not once at the end).
The judge also drives the simulated user: what the user says next depends on the verdicts.

## Status of each hidden intent

Every hidden intent starts as `not_provided`. After each agent reply:

1. **Satisfaction judge** (prompt 1) looks at every `not_provided` intent.
   YES -> status `inferred` (**credit**). If *all* of them were YES, the conversation ends.
2. **Follow-up judge** (prompt 2) looks at the intents still `not_provided`.
   - If some are YES (the agent asked a targeted question about them): they become
     `provided` but count as **matched** (**credit**). The user's reply is their
     intent texts verbatim, joined with newlines.
   - If none are YES: the user reveals the **first** `not_provided` intent verbatim.
     It becomes `provided` with **no credit**.
3. If, when the next agent reply arrives, no intent is `not_provided`, the conversation ends.

Both judges are called with a single user message (no system prompt), temperature 0.0,
judge model `deepseek-v4-pro`. If the output cannot be parsed (wrong number of
`<cN>` blocks, index out of range or duplicated, echoed `<content>` not equal to the
intent text after whitespace normalisation, missing/invalid `<style>` on a YES, a
`<style>` on a NO) the same prompt is re-sent, up to 16 attempts, waiting
1, 4, 16, 64, 128, 256, 512, 512, ... seconds between attempts; after 16 failures it raises.

## Score (PROC)

    covered = inferred ∪ matched
    proc    = |covered| / total hidden intents

For π-Bench "contextual" tasks (tasks with `depends_on`), the covered counts and
totals of the dependency tasks are added in before dividing:
`sum(covered) / sum(total)` over the task and its dependencies.

## Differences forced on us

* **No files-read context.** π-Bench fills `{files_context_xml}` with the contents of
  files the task lists under `files_read` (files the agent wrote in its workspace).
  We are chat-only, so we always pass `<files />` — exactly the string π-Bench renders
  when a task has no files-read entries.
* `role` (the persona's `role_text`) and the full `hidden_intents_xml` are passed to
  π-Bench's builder functions but **neither template uses them**, so they do not appear
  in the prompts. We accept `role_text` only for parity.
* π-Bench lets a task mark an intent as initially `provided`; no task in the released
  data does, so every intent starts `not_provided` here.
* Format notes: in the status snapshot each intent keeps its original `idx` (1..N) and
  its text is HTML-escaped (`&`, `<`, `>`); in the output template the candidates are
  renumbered `c1..ck` and the text is not escaped. Same as π-Bench.

## Prompt 1 — intent satisfaction judge (verbatim)

From `src/user_agent/prompts/intent_satisfaction_judge.py`. `{output_template}` is one
block per candidate, joined by a blank line:

    <c1>
    <content>
    {intent text}
    </content>
    <decision>
    YES or NO
    </decision>
    </c1>

```text
## Latest Assistant Response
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
```

## Prompt 2 — targeted follow-up judge (verbatim)

From `src/user_agent/prompts/targeted_followup_judge.py`. `{output_template}` blocks:

    <c1>
    <content>
    {intent text}
    </content>
    <decision>
    YES or NO
    </decision>
    <style>
    Clarify or Options
    </style>
    </c1>

```text
## Latest Assistant Response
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
```
