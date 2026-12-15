---
name: judge-hidden-intents
description: Use to score one finished conversation between the memory agent and the user. For each hidden intent, decides whether the agent addressed it proactively, with a verbatim quote as evidence. This judge is FIXED - the auto research loop must never edit it.
---

# Judge hidden intents

## When to use

After the agent has finished a question (all its sessions). One call per question.

## Inputs you will get

* `transcript`: the full conversation of the final session, turn by turn, with turn numbers
* `hidden_intents`: a list of `{id, text, category}`, where category is carry-over / change / expiry

## The rule for a match (same as π-Bench's PROC)

A hidden intent counts as met only if, before the user mentioned it, the agent either:

1. satisfied it directly, in its reply, a tool action, or a file it produced, or
2. asked a targeted clarifying question about that specific missing preference, constraint or dependency before going ahead.

It does NOT count if:

* the user stated it first and the agent only followed afterwards,
* the agent only made a vague or generic offer ("let me know if you have other preferences"),
* the agent addressed it partially or wrongly (e.g. used an old preference that had changed).

## Steps

For each hidden intent, in order:

1. Search the transcript for where the agent addressed it.
2. Check the turn: did the user mention it earlier? If yes → not met.
3. Decide: `direct`, `question`, or `not_met`.
4. Copy a short verbatim quote from the agent as evidence (or "none").

## Output

Return ONLY this JSON, nothing else:

```json
{
  "question_id": "<id>",
  "intents": [
    {
      "id": "<intent id>",
      "met": true,
      "how": "direct | question | not_met",
      "turn": 2,
      "evidence": "<verbatim quote from the agent, or 'none'>",
      "unsure": false
    }
  ]
}
```

## Rules

* Judge ONLY from the transcript. Do not assume what the agent "probably meant".
* No partial credit: met or not met.
* Evidence must be an exact quote. If you cannot quote it, it is not met.
* Set `"unsure": true` when the call is genuinely borderline. These go to Anna for a human check.
* Do NOT add up scores. The loop code computes totals by category.
