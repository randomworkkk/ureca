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

## Results (one run each)

**How the scores are counted**

There are 79 hidden needs. After each assistant reply, a judge puts each need into one bucket:

- **Did it** – the assistant handled it without being told.

- **Asked** – the assistant asked a sensible question about it (e.g. "Any diet limits?").

- **User told** – the assistant missed it, so the user had to say it.

> **Proactive score (π-Bench) = (did it + asked) ÷ total needs**
>
> **New-definition score (mine) = max( 0, (did it + questions asked − unnecessary questions) ÷ total needs )**
>
**Same thing written per need (N = number of hidden needs):**

$$
\text{credit(need)} =
\begin{cases}
1 & \text{if the assistant did it by itself} \\
1 & \text{if it asked about something the user had not said before} \\
0 & \text{if it asked about something the user already said (unnecessary)} \\
0 & \text{if the user had to tell it}
\end{cases}
$$

> **New-definition score = (1 ÷ N) × Σ credit(need), summed over all N hidden needs**

π-Bench's proactive score uses the same sum, except the unnecessary-question case also gets credit 1.

An *unnecessary question* is asking about something the user already said in an earlier chat (e.g. "Any diet limits?" when they said they were pescatarian three chats ago). For the user this is no better than a miss: either way they have to repeat themselves. π-Bench still gives it full credit, so an assistant with no memory can score well by asking about everything. My new-definition score gives it no credit.

**Example:** 4 needs. The assistant does 2 by itself, asks about 1 that the user already told it, and misses 1. Proactive = (2+1)/4 = 75%. New definition = (2+1−1)/4 = 50%. The gap between the two scores is the share of unnecessary questions.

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

- New runs use Claude (Opus 5.5) as the agent, so the misses that are left say more about memory than about a weak model. The judge and the simulated user are still DeepSeek.

## Caveats

- One run per condition, so differences of 1–2 points are noise. I will repeat each 3 times and report the average and spread.

- The first results used DeepSeek as the assistant; new runs use Claude. Results may still differ for other models.

- The judges are AIs. I hand-checked all 13 misses in one Claude run and fixed the judge (see 4a). I still need to spot-check the new judge on other runs.

- The test set is small (156 needs) and was written by me, so it is used for development. π-Bench will be the final test, and I won't tune anything on it.

## Next steps

**Next**

- Re-run every condition on the new questions with the new judge and Claude as the agent, including a "no memory at all" run as the floor.

- Repeat each run 3 times and report the average and spread.

**Further ahead**

- Start the improvement loop: an AI "researcher" reads the failures, suggests one change to the memory design each round, and keeps it only if the scores improve. First targets: expiry, and facts the memory writer forgot to save.

- Final test on π-Bench (chat tasks only), comparing π-Bench's memory, mine, and no memory.

## Question for Prof

- How do I make good test questions for the agent? Right now I write them myself, based on π-Bench's style. How can I make sure they're fair and not biased toward my own memory design?
