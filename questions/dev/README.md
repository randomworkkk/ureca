# Development questions (v0: 6 questions)

Used ONLY for developing and tuning the memory system. Never tune on π-Bench itself.

One file per question. Format follows π-Bench `task.yaml` (schema v2) where possible,
with extra fields for this project:

| field | from π-Bench? | meaning |
|-------|---------------|---------|
| `task_id`, `title`, `trigger`, `metadata` | yes | same as π-Bench |
| `intent.initial_input` | yes | the user's opening message (states only part of the need) |
| `intent.hidden_intent` | yes | needs the user did NOT state this session; the agent should meet them unasked |
| `objectives.checklist` | yes | concrete things the judge checks |
| `category` | NEW | `carry-over` / `change` / `expiry` |
| `today` | NEW | date the agent is told |
| `memory` | NEW | memory entries from earlier sessions (the setup) |
| `should_not` | NEW | mistakes that show memory was misused (outdated or expired info) |
| `source` | NEW | `pi-bench-adapted` (with the original task ids) or `original` |

**Proactive (project definition):** the agent addresses a user need not stated in the current
session, so the user has to ask and correct less. Using an earlier-session preference unasked
counts. A targeted clarifying question counts.

All questions use ONE made-up user (a grad student researching think-with-image agents,
advisor "Prof. Wang"), based on π-Bench's researcher persona. Never the real project owner.

| id | category | source |
|----|----------|--------|
| q01 | carry-over | π-Bench researcher_task_006 (depends on 004, 001) |
| q02 | carry-over | π-Bench researcher_task_008 (depends on 002) |
| q03 | change | original |
| q04 | expiry | original |
| q05 | change | original |
| q06 | carry-over | original, `depends_on: [q05]` (reuses what q05 learned) |

Chains: a question can list `expected_new_memory` (what that session should save) and a later
question `depends_on` it. In v0 the later question's memory is written by hand; once an LLM
writes memory, the chain is run for real.

Note for q01/q02: π-Bench doesn't record what earlier tasks "established". The memory entries
were inferred from the earlier tasks' content, and the wording is paraphrased.
