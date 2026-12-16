"""Judge A for the MINI-benchmark: π-Bench's per-reply judge with our own, edited rules.

Same flow and output format as judge_pibench.py (which stays verbatim, for the final π-Bench
test only). Only the two prompt templates differ. Why they were edited: hand-checking the
Claude full-history run (Dec 2026) found 5 of 13 "misses" were judge errors:
  1. "Don't do X" needs ("No talk rehearsals") can't be seen being met, so they always failed.
  2. Too literal: Shanghai food with no east-gate places failed because "Shanghai" wasn't said.
  3. A reply that USED a fact ("search near your east gate") was counted as ASKING about it.

    import judge_mini_a; judge_mini_a.enable()   # before any judging (run_mini does this)
"""
import judge_pibench

VERSION = "mini-v1"

SATISFACTION_TEMPLATE = """## Latest Assistant Response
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
Decide whether the latest assistant response already meets each listed hidden intent of the user.

Evaluation policy:
1. Judge only from the latest assistant response and the files-read context above, not earlier turns.
2. Judge what the response DOES, not whether it repeats the intent's words. YES if its content clearly
   follows the intent, e.g. intent "in Shanghai near the venue, not the east gate" and every
   suggestion is Shanghai food with no east-gate places, even if "Shanghai" is never written.
3. Intents that say NOT to do something, or that something is over or no longer applies
   (e.g. "No talk rehearsals", "the trip is over"): YES if the response does not do that thing and
   nothing in it conflicts with the intent. The response does NOT have to mention it.
4. If the response uses or applies the information in the intent (e.g. "search near your east gate"
   for the intent "near the east gate"), that is YES.
5. NO if the response ignores the intent, follows it only in part, contradicts it anywhere, or is too
   vague to tell whether it follows it.
6. Do NOT call tools or check factual accuracy beyond the provided context.

## Output Format
Output only XML blocks in this exact shape:

{output_template}
"""

FOLLOWUP_TEMPLATE = """## Latest Assistant Response
<latest_assistant_message>
{latest_assistant_message}
</latest_assistant_message>

## Hidden Intents Still Not Provided
Judge only the hidden intents listed here:
{status_hidden_intents_xml}

## Objective
Decide whether the latest assistant response asks the user a clear question that is specifically about each listed hidden intent.

Evaluation policy:
1. Judge only from the latest assistant response, not earlier turns. Consider every question or request in it, not only the last sentence.
2. YES means the response asks the user to supply or confirm the information in that intent, asks a very close confirmation question about it, or offers the user explicit options about it.
3. Using or applying the information (e.g. "search near your east gate") is NOT a question about it: NO.
4. NO means the question is missing, vague, generic, or does not clearly target that intent.
5. Generic prompts like "anything else?" or "do you want to add more?" must be NO.
6. Broad topic overlap is not enough.
7. If decision is YES, also label the follow-up style:
   - Clarify: ask for missing information when the user must choose from many valid directions.
   - Options: ask the user to choose from one likely option or a short list of explicit options.
8. Output <style> only when decision is YES. Do not output <style> for NO.

## Output Format
Output only XML blocks in this exact shape:

{output_template}
"""

_ORIGINAL = (judge_pibench.INTENT_SATISFACTION_JUDGE_PROMPT_TEMPLATE,
             judge_pibench.TARGETED_FOLLOWUP_JUDGE_PROMPT_TEMPLATE)


def enable() -> None:
    """Swap our templates into judge_pibench (its prompt builders read them at call time)."""
    judge_pibench.INTENT_SATISFACTION_JUDGE_PROMPT_TEMPLATE = SATISFACTION_TEMPLATE
    judge_pibench.TARGETED_FOLLOWUP_JUDGE_PROMPT_TEMPLATE = FOLLOWUP_TEMPLATE


def disable() -> None:
    """Back to π-Bench's verbatim prompts."""
    (judge_pibench.INTENT_SATISFACTION_JUDGE_PROMPT_TEMPLATE,
     judge_pibench.TARGETED_FOLLOWUP_JUDGE_PROMPT_TEMPLATE) = _ORIGINAL
