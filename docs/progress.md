# Progress

Last updated: 29 Dec 2026

**Question:** does structured memory make an AI agent more proactive than unstructured memory?

**Where we are:** on Lin, structured memory scores higher than plain memory. The new memory harness looks slightly better than structured memory without it, but the gap is small and there are few runs. Plain memory has not been tested on Sam and Rachel yet.

Every run, sorted by persona and memory type: [runs/README.md](../runs/README.md)

## Status

| Step | Status |
|---|---|
| Edited judge and reviewed questions | Done |
| Lin: plain, structured, full history (DeepSeek and Claude) | Done, 1 run each at first |
| Two new personas: Sam (things keep changing) and Rachel (many people) | Done |
| New memory harness, agent unchanged | Done, 2 runs per persona |
| Structured without harness, repeated | Done, 3 runs per persona |
| Plain memory on Sam and Rachel | **Not done** |
| Repeat runs of full history and plain memory | **Not done** |
| Improvement loop | On hold |
| Long test (Lin's extra 30 chats) | Later |
| Final test on π-Bench | Later |

## Results so far

Score = proactivity (new definition), in %. The agent is DeepSeek. Number of runs in brackets.

| Memory | Lin | Sam | Rachel | Average |
|---|---|---|---|---|
| Plain | 77.3 (1) | not run | not run | |
| Structured, without harness | 86.2 (3) | 88.0 (3) | 92.4 (3) | 88.9 |
| Structured, with new memory harness | 87.3 (2) | 91.0 (2) | 92.7 (2) | 90.3 |
| Full history | 88.0 (1) | 94.4 (1) | 93.3 (1) | 91.9 |

With Claude as the agent (Lin only, 1 run each): plain 76.0, structured without harness 93.3, full history 94.7.

## With and without the harness

The harness changes only the memory: what the writer saves, and how the notes are grouped when the agent reads them. The agent's instructions are the same in both.

| Persona | Without: each run | With: each run | Difference in average |
|---|---|---|---|
| Lin | 81.3, 84.0, 93.3 | 85.3, 89.3 | +1.1 |
| Sam | 87.5, 87.5, 88.9 | 91.7, 90.3 | +3.0 |
| Rachel | 92.0, 92.0, 93.3 | 93.3, 92.0 | +0.2 |

- **Sam** is the clearest gain: both runs with the harness beat all three without it. Missed needs caused by missing notes fell from about 6 to 2 per run.
- **Lin and Rachel:** the difference is smaller than the normal change from run to run, so we can't say the harness helped.
- **Cost:** per run, the agent and memory writer use about 154,000 tokens with the harness and 133,000 without it (about 16% more). Full history uses about 366,000.

An earlier version also changed the agent's instructions (Lin 90.7, Sam 81.9, Rachel 94.7, 1 run each). It is left out of the comparison because it changes two things at once.

## What we can't claim yet

- That structured beats plain in general: plain has 1 run with these questions, on Lin only.
- That the harness is better overall: the lead is 1.4 points, mostly from Sam.
- How structured compares with full history: full history has 1 run per persona, and Lin's runs alone vary by up to 12 points.

## Next steps

1. Run plain memory on Sam and Rachel, 2 runs each. This is the main gap in answering the question.
2. Repeat full history, and plain memory on Lin, so every average has more than one run.
3. Check a sample of the judge's decisions by hand.

## Timeline

| Date | What happened |
|---|---|
| 3–8 Dec | First runs on π-Bench's own tasks |
| 12–15 Dec | First mini-benchmark runs on Lin, with the first questions and original judge (not comparable with the results above) |
| 17–18 Dec | Edited judge and reviewed questions; Lin run again with DeepSeek and Claude |
| 18 Dec | Sam and Rachel questions written |
| 22–23 Dec | Harness built; first runs on Sam and Rachel |
| 23 Dec | Harness changed to memory only; 2 runs with it and 2 more without it on every persona |
