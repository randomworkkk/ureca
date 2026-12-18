# 19 Dec meeting

## What I did

- Built a small test set of my own: 28 chats with one made-up user (Lin, a grad student) over about three months, Oct–Dec. In each chat Lin wants things they said in earlier chats (preferences, plans, dates) without repeating them.

- Each hidden need is one of four kinds: carry-over (remember it), change (use the updated version), expiry (know it's over), or new (not from memory). There are 79 needs in total.

- Scored with two judges: one copies π-Bench's exact rule, so I can compare with the paper. The other uses my new definition, which also counts how often the user had to tell or correct the assistant, and asking about something it should have remembered.

- Compared three ways of giving the assistant memory, all using the same DeepSeek model:

  - **Plain:** π-Bench's own memory: one free-form notes file that the AI rewrites after each chat.

  - **Structured:** my design: short labelled entries with type, date, expiry date and whether an entry has been replaced.

  - **Full history:** no memory system; every earlier chat is pasted in whole. This shows what is possible if nothing is ever lost.

## Definitions

- **Proactivity (π-Bench):** the assistant deals with a hidden need before the user has to state it, either by meeting it directly or by asking a relevant question about it. Any relevant question gets full credit.

- **Proactivity (new definition):** the assistant meets a user need that was not stated in the current chat, so the user has to tell and correct it less. Using a preference from an earlier chat without being asked counts, and so does a targeted question about something genuinely new. Asking about something the user already said in an earlier chat does not count, because the user still has to repeat themselves. Irrelevant or annoying moves are counted separately as a cost.

- **Why the difference matters:** if an assistant has 3 hidden needs and only asks about all 3, even though the user said all of them before, π-Bench gives 100% but the new-definition score is 0%. So π-Bench can make an assistant with no memory look good, and may understate how much memory helps.

## First results (old judge, old questions, DeepSeek agent; one run each)

*These were made before I changed the judge and the questions (see "Changes to the judge and the questions" below), so they will be replaced by new runs.*

**How the scores are counted**

There are 79 hidden needs. After each assistant reply, a judge puts each need into one bucket:

- **Did it** – the assistant handled it without being told.

- **Asked** – the assistant asked a sensible question about it (e.g. "Any diet limits?").

- **User told** – the assistant missed it, so the user had to say it.

> **Proactive score (π-Bench) = (did it + asked) ÷ total needs**
>
> **New-definition score (mine) = max( 0, (did it + questions asked − unnecessary questions) ÷ total needs )**

An *unnecessary question* is asking about something the user already said in an earlier chat (e.g. "Any diet limits?" when they said they were pescatarian three chats ago). For the user this is no better than a miss: either way they have to repeat themselves. π-Bench still gives it full credit, so an assistant with no memory can score well by asking about everything. My new-definition score gives it no credit.

**Counting rules**

- Scores are counted per hidden need, not per question. Each need ends with exactly one status (did it, asked, or user told), so asking about the same need twice is still one need.

- An unnecessary question is always one of the "asked" needs, so good questions can never be below 0. The new-definition score is therefore always between 0% and 100%.

- Example: 3 needs, and the assistant asks 5 questions (all 3 needs were already told before, plus one repeat and one off-topic question). New definition = (0 + 3 − 3) ÷ 3 = 0%, not negative.

- Extra questions are not hidden: repeats and off-topic questions are reported separately as "unnecessary questions" and "irrelevant moves" in the effort table.

|  | **Plain (π-Bench)** | **Structured** | **Full history** |
|----|:--:|:--:|:--:|
| Remembering preferences (carry-over) | 72% | 80% | **83%** |
| Using updated info (change) | 25% | **100%** | **100%** |
| Knowing something is over (expiry) | **80%** | 60% | 60% |
| Proactive score, overall | 68% | 81% | **82%** |
| New-definition score, overall | 66% | 76% | **78%** |
| Times the user had to tell it | 25 | 15 | **14** |
| Times the user corrected it | 8 | 4 | **1** |
| Unnecessary questions | **2** | 4 | 3 |
| Did something the user said not to | 6 | 1 | **0** |

**What this means**

- Structured memory clearly beats π-Bench's own memory: 81% vs 68%. The user had to tell it things 15 times instead of 25 and correct it 4 times instead of 8.

- The biggest gap is on changes (100% vs 25%). π-Bench's notes file never replaced "vegetarian" with "now pescatarian", so the assistant kept using the old fact.

- Even with everything in front of it, the assistant with full history often missed facts (e.g. forgot "keep replies short", and suggested talk rehearsals after the talk was over). So having the information is not enough; how it is presented matters.

- Weak spot: knowing when something has expired (60% for both mine and full history). This is the first thing I will try to improve.

### Cost (how practical each one is)

|  | **Plain (π-Bench)** | **Structured (mine)** | **Full history** |
|----|:--:|:--:|:--:|
| Memory text shown to assistant (average) | ~10,000 chars | **~4,000 chars** | ~24,000 chars |
| …by the last chat | ~12,000 | **~6,000** | ~49,000 (keeps growing) |
| Total tokens used by the system | 432k | **164k** | 378k |

*Tokens are the pieces of text the AI reads (input) and writes (output); cost depends on them. Judge tokens are left out because they are part of testing, not part of the system.*

**What this means**

- Structured memory scores about the same as pasting in the whole history, using about 2.3× fewer tokens and 8× less text by the last chat. The history approach keeps getting more expensive as chats pile up, and the test only covers three months.

## Changes to the judge and the questions

After checking every miss by hand, I found problems in both the judge and the questions, so I fixed them. The results above are from before these fixes; new runs will replace them.

**a) The judge**

Why: 5 of the 13 misses in the Claude full-history run (see c) were the judge's mistake, not the assistant's. π-Bench's judge has three blind spots:

  1.  It cannot see "don't do X" needs being met. Example: "no talk rehearsals, the talk is over". The plan had no rehearsals, but the judge looks for something being said, so it marked a miss.

  2.  It is too literal. Example: while Lin was in Shanghai, the assistant suggested Shanghai food and nothing near the east gate, but never wrote the word "Shanghai", so it was marked a miss.

  3.  It mistakes using a fact for asking about it. Example: "search near your east gate" was counted as a question about the east gate, and then as an unnecessary one.

I rewrote the judge's rules for my own test set to fix these three. π-Bench's original judge stays unchanged for the final π-Bench test.

**b) The questions**

Why: the first version (28 chats) was modelled on π-Bench's questions. Checking the misses by hand showed some needs were unfair or unclear, so a miss did not always mean the memory failed.

- Removed needs that were not really needed (e.g. "ask how the submission went") or were a stretch (e.g. a Plan B table for canteen food, when Lin only asked for Plan B on training and day plans).

- Fixed unclear wording and dates, and replaced one odd question (an email to the workshop organisers now asks for a short description of her paper, so her topic is genuinely needed).

- A preference change now counts as "change" only the first time it matters. Later uses count as normal reuse, so one change is not counted five times.

- Added a new kind of need, "situation": Lin usually skips street food, then goes on a relaxed holiday to Hanoi. A soft habit may loosen on holiday, so asking "want to try street food this time?" is a good question and gets credit. Firm rules (pescatarian) still apply.

- Extended the test set from 28 chats (Oct–Dec) to 58 chats (Oct–May), now 156 needs, so memory has to hold up over a longer time.

**c) Full history with Claude**

I also ran full history with Claude (Opus 5.5) as the assistant, to see how much of the misses come from the model, and compared it with DeepSeek (same old questions and old judge):

|  | **DeepSeek** | **Claude** |
|----|:--:|:--:|
| Proactive score | 82% | 85% |
| New-definition score | 78% | 84% |

Even Claude, with every earlier chat in front of it, did not reach 100%. Of its 13 misses, 5 were judge mistakes (see a), and most of the rest were slips in reasoning about dates.

**d) The agent model**

- New runs use both DeepSeek and Claude (Opus 5.5) as the agent, to see how much depends on the model. The judge, the simulated user and the memory writer are always DeepSeek.

## New results (new judge, new questions s01–s28; one run each)

75 hidden needs over 27 chats. The judge, the simulated user and the memory writer are DeepSeek in every run; only the agent changes.

|  | **Plain (π-Bench)** | **Structured (mine)** | **Full history** | **Structured (mine)** | **Full history** |
|----|:--:|:--:|:--:|:--:|:--:|
| Agent | DeepSeek | DeepSeek | DeepSeek | Claude | Claude |
| Proactive score (π-Bench) | 83% | 83% | 91% | 93% | **95%** |
| New-definition score | 77% | 81% | 88% | 93% | **95%** |
| Remembering preferences (carry-over, 66 needs) | 76% | 80% | 89% | 96% | **97%** |
| Using updated info (change, 4 needs) | 100% | 100% | 100% | 100% | 100% |
| Knowing something is over (expiry, 4 needs) | **100%** | **100%** | 75% | 75% | 75% |
| Times the user had to tell it | 13 | 13 | 7 | 5 | **4** |
| Times the user corrected it | 7 | 3 | 2 | **0**\* | 1 |
| Unnecessary questions | 4 | 1 | 2 | **0** | **0** |
| Did something the user said not to | 5 | **0** | **0** | **0**\* | **0** |
| Text the agent read (input tokens) | 137k | 42k | 227k | **39k** | 291k |

\*Counted over 26 of the 27 chats: the second judge failed on one chat (s21). The scores above it include all 27.

**What this means**

- With DeepSeek, my structured memory and π-Bench's memory tie on π-Bench's score (83%), but mine is better on the new definition (81% vs 77%): π-Bench's memory needed more than twice as many corrections and broke "don't do X" rules 5 times. π-Bench's score does not see this.

- With Claude, my structured memory comes within 2 points of full history (93% vs 95%) while the agent reads about 7× less text. With DeepSeek the gap is 7 points (81% vs 88%).

- Changes are handled perfectly everywhere. The remaining gap is mostly remembering older preferences. (Expiry has only 4 needs, so one miss moves it by 25 points.)

## Claude vs DeepSeek (same memory, same questions)

|  | **Structured: DeepSeek** | **Structured: Claude** | **Full history: DeepSeek** | **Full history: Claude** |
|----|:--:|:--:|:--:|:--:|
| New-definition score | 81% | **93%** (+12) | 88% | **95%** (+7) |
| Times the user had to tell it | 13 | **5** | 7 | **4** |
| Times the user corrected it | 3 | **0** | 2 | **1** |
| Unnecessary questions | 1 | **0** | 2 | **0** |
| Text the agent wrote (output tokens) | 39k | **21k** | 52k | **31k** |

- Claude is better in every row, and gains most with structured memory (+12 vs +7). So a stronger agent gets much more out of short, structured notes.

- Claude also writes about 40% less, so its answers are shorter while meeting more needs.

- The gap between structured memory and full history shrinks from 7 points (DeepSeek) to 2 points (Claude). About half of DeepSeek's misses are the agent not using what is in memory; the other half are the memory writer not saving it (see below).

**Why Claude does better with the same memory**

I compared the two structured runs need by need (the memory writer is DeepSeek in both):

- **Using the memory (6 of DeepSeek's 13 misses).** The information was in memory, but DeepSeek gave a generic answer. Claude applied it: e.g. in an email to her computer-vision advisor it explained the agent terms in a few words; in a meal plan it set protein to her 68 kg and put a snack before evening gym.

- **Saving the memory (7 misses).** The same DeepSeek writer saved different things in the two runs. In the DeepSeek run it dropped "arXiv link and open-source status for each paper" until very late, and wrongly replaced the group-dinner budget with the daily-meal budget. In the Claude run it saved both properly. The writer seems to react to how clearly the agent's replies spell things out, so it is the less reliable part.

**What I built next:** a stronger "harness" for DeepSeek, i.e. clearer instructions. The agent is told to go through every note and apply each one that fits; the writer is told to also save formats, budgets and to-dos, and not to replace an entry meant for a different situation. Built, not yet tested.

## Caveats

- One run per condition, so differences of 1–2 points are noise. I will repeat each 3 times and report the average and spread.

- Results depend a lot on the agent model (see New results).

- The judges are AIs. I hand-checked all 13 misses in one Claude run and fixed the judge (see "Changes to the judge and the questions"). I still need to spot-check the new judge on other runs.

- The test set is small (156 needs) and was written by me, so it is used for development. π-Bench will be the final test, and I won't tune anything on it.

## My direction

- **Goal:** make my structured memory with DeepSeek as good as full history with DeepSeek, or at least much closer. Right now it is 81% vs 88% (new definition).

- **Why DeepSeek:** with Claude the gap is already small (93% vs 95%), so there is little left to show. With DeepSeek the gap is 7 points, and memory has to do more of the work, so a better memory design shows up clearly.

- **Why it matters:** if short structured notes can match pasting in every earlier chat, you get the same proactivity while reading far less text (42k vs 227k input tokens with DeepSeek), and the cost does not keep growing as chats pile up.

- **Where the gap comes from:** about half of DeepSeek's misses are the agent not using what is in memory, and half are the memory writer not saving it. So I will work on both: how the notes are shown to the agent, and what the writer saves.

## Next steps

**Next**

- Test the new DeepSeek harness (clearer instructions for the agent and the writer) and see how much of the 7-point gap it closes.

- Tune on chats s01–s28, then check on s29–s58 (chats it was not tuned on), so the gain is not just fitted to these questions.

- Check on two new made-up users that are being written now: one who changes their mind often, and one who deals with many different people. This tests whether the memory design works beyond Lin.

- Repeat runs (3 each) and report the average and spread.

**Further ahead**

- Final test on π-Bench (chat tasks only), comparing π-Bench's memory, mine, and no memory.

- Maybe: an automatic improvement loop (an AI "researcher" that changes the memory design each round). On hold for now; it now has a clear target (close the gap to full history with DeepSeek), so I may restart it if hand-tuning stalls.

## Question for Prof

- How do I make good test questions for the agent? Right now I write them myself, based on π-Bench's style. How can I make sure they're fair and not biased toward my own memory design?
