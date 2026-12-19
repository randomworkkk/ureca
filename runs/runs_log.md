# Mini-benchmark runs

Made by `loop/report_runs.py`. Proc = π-Bench score, New def = my new-definition score, formerly 'strict' (no credit for unnecessary questions). System tokens = agent + memory writer (judge left out). Judge: pibench = pi-Bench's verbatim judge; mini-v1 = our edited judge (loop/judge_mini_a.py). Compare scores only within the same judge AND the same question set (v1 = original 79 needs; v2 = reviewed set, 75 needs; v3 = v2 + 30 sessions s29-s58, 157 needs).

## Averages per condition (± spread across runs)

| Condition | Agent model | Judge | Questions | Runs | Proc % | New def % | User told | Corrections | System tokens |
|---|---|---|---|---|---|---|---|---|---|
| plain | deepseek-v4-flash | pibench | v1 | 3 | 67.1 ± 1.8 | 61.2 ± 3.3 | 26.0 ± 1.4 | 9.0 ± 2.9 | 440,813 |
| structured | deepseek-v4-flash | pibench | v1 | 3 | 82.2 ± 2.4 | 79.2 ± 2.9 | 13.7 ± 1.9 | 2.7 ± 0.9 | 154,616 |
| history | deepseek-v4-flash | pibench | v1 | 3 | 81.6 ± 0.9 | 75.6 ± 2.1 | 14.3 ± 0.5 | 2.3 ± 0.9 | 466,560 |
| none | deepseek-v4-flash | pibench | v1 | 1 | 21.5 | 13.9 | 62.0 | 4.0 | 185,243 |
| history | claude-opus-5-5 | pibench | v1 | 1 | 84.8 | 83.5 | 12.0 | 2.0 | 529,379 |
| history | deepseek-v4-flash | mini-v1 | v3 | 1 | 90.7 | 88.0 | 7.0 | 2.0 | 278,969 |
| plain | deepseek-v4-flash | mini-v1 | v3 | 1 | 82.7 | 77.3 | 13.0 | 7.0 | 389,918 |
| structured | deepseek-v4-flash | mini-v1 | v3 | 1 | 82.7 | 81.3 | 13.0 | 3.0 | 125,966 |
| history | claude-opus-5-5 | mini-v1 | v3 | 1 | 94.7 | 94.7 | 4.0 | 1.0 | 322,633 |
| structured | claude-opus-5-5 | mini-v1 | v3 | 1 | 93.3 | 93.3 | 5.0 | 0.0 | 104,195 |
| plain | claude-opus-5-5 | mini-v1 | v3 | 1 | 78.7 | 76.0 | 16.0 | 9.0 | 457,352 |

## Every run

| Run | Condition | Model | Judge | Questions | Proc | New def | Told | Corr | Agent in / out | Writer in / out | Judge in / out | System |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20261212_144656_mini_plain | plain | deepseek-v4-flash | pibench | v1 | 68.4 | 65.8 | 25 | 8 | 180,825 / 41,459 | 110,797 / 98,717 | 202,325 / 147,636 | 431,798 |
| 20261212_144656_mini_structured | structured | deepseek-v4-flash | pibench | v1 | 81.0 | 75.9 | 15 | 4 | 60,934 / 33,138 | 36,581 / 33,098 | 111,211 / 107,182 | 163,751 |
| 20261213_150331_mini_history | history | deepseek-v4-flash | pibench | v1 | 82.3 | 78.5 | 14 | 1 | 339,026 / 39,331 | 0 / 0 | 325,295 / 126,146 | 378,357 |
| 20261213_154857_mini_plain | plain | deepseek-v4-flash | pibench | v1 | 68.4 | 59.5 | 25 | 13 | 190,622 / 43,061 | 105,639 / 93,810 | 192,734 / 157,414 | 433,132 |
| 20261213_154859_mini_plain | plain | deepseek-v4-flash | pibench | v1 | 64.6 | 58.2 | 28 | 6 | 202,591 / 47,894 | 109,960 / 97,065 | 201,108 / 152,090 | 457,510 |
| 20261213_154901_mini_structured | structured | deepseek-v4-flash | pibench | v1 | 85.5 | 82.9 | 11 | 2 | 49,828 / 34,501 | 35,098 / 30,920 | 119,032 / 93,096 | 150,347 |
| 20261213_154903_mini_structured | structured | deepseek-v4-flash | pibench | v1 | 80.0 | 78.7 | 15 | 2 | 49,729 / 34,612 | 34,706 / 30,703 | 121,542 / 94,230 | 149,750 |
| 20261213_154905_mini_history | history | deepseek-v4-flash | pibench | v1 | 82.3 | 74.7 | 14 | 3 | 403,412 / 47,818 | 0 / 0 | 348,469 / 150,023 | 451,230 |
| 20261213_154907_mini_history | history | deepseek-v4-flash | pibench | v1 | 80.3 | 73.7 | 15 | 3 | 501,290 / 68,802 | 0 / 0 | 432,146 / 158,085 | 570,092 |
| 20261213_154909_mini_none | none | deepseek-v4-flash | pibench | v1 | 21.5 | 13.9 | 62 | 4 | 69,694 / 115,549 | 0 / 0 | 205,680 / 102,168 | 185,243 |
| 20261215_213511_mini_history_claude | history | claude-opus-5-5 | pibench | v1 | 84.8 | 83.5 | 12 | 2 | 491,604 / 37,775 | 0 / 0 | 346,960 / 120,637 | 529,379 |
| 20261217_180501_mini_history | history | deepseek-v4-flash | mini-v1 | v3 | 90.7 | 88.0 | 7 | 2 | 226,782 / 52,187 | 0 / 0 | 257,843 / 100,602 | 278,969 |
| 20261217_180501_mini_plain | plain | deepseek-v4-flash | mini-v1 | v3 | 82.7 | 77.3 | 13 | 7 | 136,870 / 53,270 | 106,299 / 93,479 | 178,512 / 125,157 | 389,918 |
| 20261217_180501_mini_structured | structured | deepseek-v4-flash | mini-v1 | v3 | 82.7 | 81.3 | 13 | 3 | 42,092 / 39,062 | 30,461 / 14,351 | 120,785 / 90,298 | 125,966 |
| 20261217_193836_mini_history_claude | history | claude-opus-5-5 | mini-v1 | v3 | 94.7 | 94.7 | 4 | 1 | 291,385 / 31,248 | 0 / 0 | 281,819 / 90,323 | 322,633 |
| 20261217_201207_mini_structured_claude | structured | claude-opus-5-5 | mini-v1 | v3 | 93.3 | 93.3 | 5 | 0 | 39,201 / 21,444 | 26,773 / 16,777 | 103,526 / 83,106 | 104,195 |
| 20261218_220319_mini_plain_claude | plain | claude-opus-5-5 | mini-v1 | v3 | 78.7 | 76.0 | 16 | 9 | 225,523 / 36,235 | 102,981 / 92,613 | 172,608 / 124,421 | 457,352 |
