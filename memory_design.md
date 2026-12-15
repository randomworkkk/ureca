# Base memory idea (v0)

This is the starting design. The researcher loop will later propose changes to it.

## 1. What one memory entry looks like

| field         | meaning                                   | allowed values                          |
|---------------|-------------------------------------------|-----------------------------------------|
| `content`     | the thing to remember, with full detail   | free text                               |
| `type`        | what kind of thing it is                  | `preference` / `goal` / `fact`          |
| `scope`       | where it applies                          | free text, e.g. "emails to supervisor"  |
| `since`       | when it was learned                       | a date (YYYY-MM-DD), or empty           |
| `expiry`      | last day it is current                    | a date, or `never` (= no known end)     |
| `status`      | is it still current                       | `active` / `superseded` / `expired`     |
| `replaced_by` | if superseded, which entry replaced it    | an entry id, or empty                   |

Rules:
- Never delete an entry. When something changes, mark the old one `superseded` and
  point `replaced_by` at the new one.
- **Superseded** = outdated/wrong now → hidden from the agent.
- **Expired** = finished, not wrong → shown in a "Past" section, so the agent can
  still follow up (e.g. "your presentation was on 30 Nov").
- Important dates are written inside `content` too, never only in a label.
- The agent is told today's date.
- "never" is not shown to the agent; an end date is shown only when there is one.

## 2. What the agent sees (structured)

```
Today's date is 2026-12-03.
What you know about the user from earlier sessions:

Current:
- [preference | paper recommendations | since 2026-11-10] Prefers papers from 2024 onwards only
- [preference | emails to advisor | since 2026-11-20] Wants emails to Prof. Wang short and casual: ...

Past (no longer current):
- [goal | talk prep | since 2026-11-01 | ended 2026-11-30] Preparing a lab group-meeting talk, on 30 Nov 2026
```

## 3. Example entries (demo in `src/ureca_memory/__init__.py`)

| id | case | status | shown as |
|----|------|--------|----------|
| m1 papers from 2024 onwards | carry-over | active | Current |
| m2 formal emails | change (old) | superseded → m3 | hidden |
| m3 short and casual emails | change (new) | active | Current |
| m4 group-meeting talk, on 30 Nov | expiry | expired | Past |

## 4. v0 decisions (starting defaults; the researcher loop may change them)

- **Who writes entries?** v0: written by hand in each test question's setup.
  Later: an LLM reads the session at the end and writes/supersedes entries (needs API).
- **How does the agent get the memories?** ALL current + past entries go in the first
  (system) message. No search, so search quality can't be a confound.
- **How is `scope` matched?** Not matched by code. The scope is a label; the agent decides.
- **When does an entry expire?** Before each session, anything whose `expiry` date has
  passed is marked `expired`.

## 5. Baseline — STILL OPEN

Current code (option A): plain = the same visible sentences (current + past), no labels,
no sections. Only the labels/sections differ.

Option B: plain = every sentence ever written, including superseded ones, like a diary.
Tests the whole structured system (labels + hiding outdated entries) against normal notes.
