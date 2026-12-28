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
| structured | deepseek-v4-flash | mini-v1 | v3 | 3 | 87.6 ± 4.4 | 86.2 ± 5.1 | 9.3 ± 3.3 | 1.0 ± 1.4 | 119,420 |
| history | claude-opus-5-5 | mini-v1 | v3 | 1 | 94.7 | 94.7 | 4.0 | 1.0 | 322,633 |
| structured | claude-opus-5-5 | mini-v1 | v3 | 1 | 93.3 | 93.3 | 5.0 | 1.0 | 104,195 |
| plain | claude-opus-5-5 | mini-v1 | v3 | 1 | 78.7 | 76.0 | 16.0 | 9.0 | 457,352 |
| structured+harness | deepseek-v4-flash | mini-v1 | v3 | 1 | 92.0 | 90.7 | 6.0 | 1.0 | 147,060 |
| structured+harness | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 1 | 81.9 | 81.9 | 13.0 | 4.0 | 185,941 |
| structured | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 3 | 88.4 ± 0.7 | 88.0 ± 0.7 | 8.3 ± 0.5 | 3.0 ± 0.8 | 135,349 |
| structured+harness | deepseek-v4-flash | mini-v1 | persona_family-v1 | 1 | 96.0 | 94.7 | 3.0 | 1.0 | 179,411 |
| structured | deepseek-v4-flash | mini-v1 | persona_family-v1 | 3 | 95.1 ± 0.6 | 92.4 ± 0.6 | 3.7 ± 0.5 | 1.7 ± 0.5 | 143,780 |
| history | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 1 | 94.4 | 94.4 | 4.0 | 3.0 | 386,590 |
| history | deepseek-v4-flash | mini-v1 | persona_family-v1 | 1 | 93.3 | 93.3 | 5.0 | 3.0 | 432,880 |
| structured+harnessmem | deepseek-v4-flash | mini-v1 | v3 | 2 | 88.7 ± 3.4 | 87.3 ± 2.0 | 8.5 ± 2.5 | 2.0 ± 1.0 | 145,002 |
| structured+harnessmem | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 2 | 91.7 ± 1.4 | 91.0 ± 0.7 | 6.0 ± 1.0 | 2.0 ± 1.0 | 141,314 |
| structured+harnessmem | deepseek-v4-flash | mini-v1 | persona_family-v1 | 2 | 94.7 ± 1.4 | 92.7 ± 0.6 | 4.0 ± 1.0 | 2.5 ± 1.5 | 176,218 |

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
| 20261217_201207_mini_structured_claude | structured | claude-opus-5-5 | mini-v1 | v3 | 93.3 | 93.3 | 5 | 1 | 39,201 / 21,444 | 26,773 / 16,777 | 103,526 / 83,106 | 104,195 |
| 20261218_220319_mini_plain_claude | plain | claude-opus-5-5 | mini-v1 | v3 | 78.7 | 76.0 | 16 | 9 | 225,523 / 36,235 | 102,981 / 92,613 | 172,608 / 124,421 | 457,352 |
| 20261222_184122_mini_structured+harness | structured+harness | deepseek-v4-flash | mini-v1 | v3 | 92.0 | 90.7 | 6 | 1 | 45,407 / 35,217 | 51,190 / 15,246 | 109,485 / 80,441 | 147,060 |
| 20261223_004048_mini_structured+harness_changer | structured+harness | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 81.9 | 81.9 | 13 | 4 | 51,888 / 56,074 | 47,611 / 30,368 | 104,333 / 64,093 | 185,941 |
| 20261223_004048_mini_structured_changer | structured | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 88.9 | 87.5 | 8 | 2 | 29,438 / 58,894 | 29,682 / 18,199 | 98,314 / 76,090 | 136,213 |
| 20261223_004050_mini_structured+harness_family | structured+harness | deepseek-v4-flash | mini-v1 | persona_family-v1 | 96.0 | 94.7 | 3 | 1 | 44,160 / 65,600 | 53,617 / 16,034 | 95,529 / 59,788 | 179,411 |
| 20261223_004050_mini_structured_family | structured | deepseek-v4-flash | mini-v1 | persona_family-v1 | 96.0 | 92.0 | 3 | 2 | 27,187 / 67,422 | 32,924 / 11,291 | 92,380 / 51,613 | 138,824 |
| 20261223_004433_mini_history_changer | history | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 94.4 | 94.4 | 4 | 3 | 310,841 / 75,749 | 0 / 0 | 350,484 / 79,301 | 386,590 |
| 20261223_004435_mini_history_family | history | deepseek-v4-flash | mini-v1 | persona_family-v1 | 93.3 | 93.3 | 5 | 3 | 358,516 / 74,364 | 0 / 0 | 352,717 / 76,961 | 432,880 |
| 20261223_120542_mini_structured+harnessmem | structured+harnessmem | deepseek-v4-flash | mini-v1 | v3 | 85.3 | 85.3 | 11 | 3 | 44,442 / 37,935 | 52,663 / 18,645 | 106,237 / 97,410 | 153,685 |
| 20261223_120544_mini_structured+harnessmem_changer | structured+harnessmem | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 93.1 | 91.7 | 5 | 1 | 34,090 / 44,088 | 46,532 / 21,848 | 97,978 / 69,610 | 146,558 |
| 20261223_120546_mini_structured+harnessmem_family | structured+harnessmem | deepseek-v4-flash | mini-v1 | persona_family-v1 | 96.0 | 93.3 | 3 | 1 | 35,265 / 63,313 | 52,986 / 18,609 | 96,573 / 68,936 | 170,173 |
| 20261223_120548_mini_structured+harnessmem | structured+harnessmem | deepseek-v4-flash | mini-v1 | v3 | 92.0 | 89.3 | 6 | 1 | 40,194 / 27,445 | 50,207 / 18,474 | 99,859 / 82,050 | 136,320 |
| 20261223_120550_mini_structured+harnessmem_changer | structured+harnessmem | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 90.3 | 90.3 | 7 | 3 | 28,765 / 46,331 | 45,399 / 15,576 | 91,272 / 65,715 | 136,071 |
| 20261223_120552_mini_structured+harnessmem_family | structured+harnessmem | deepseek-v4-flash | mini-v1 | persona_family-v1 | 93.3 | 92.0 | 5 | 4 | 38,478 / 68,868 | 53,585 / 21,333 | 98,536 / 53,681 | 182,264 |
| 20261223_130627_mini_structured | structured | deepseek-v4-flash | mini-v1 | v3 | 86.7 | 84.0 | 10 | 0 | 40,473 / 33,841 | 29,595 / 12,639 | 101,481 / 74,770 | 116,548 |
| 20261223_130629_mini_structured_changer | structured | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 87.5 | 87.5 | 9 | 4 | 23,734 / 52,895 | 28,031 / 13,209 | 94,926 / 78,394 | 117,869 |
| 20261223_130631_mini_structured_family | structured | deepseek-v4-flash | mini-v1 | persona_family-v1 | 94.7 | 92.0 | 4 | 2 | 30,808 / 65,172 | 35,576 / 11,551 | 93,337 / 58,861 | 143,107 |
| 20261223_130633_mini_structured | structured | deepseek-v4-flash | mini-v1 | v3 | 93.3 | 93.3 | 5 | 0 | 35,896 / 34,979 | 32,198 / 12,673 | 100,309 / 67,655 | 115,746 |
| 20261223_130635_mini_structured_changer | structured | deepseek-v4-flash | mini-v1 | persona_changer-v1 | 88.9 | 88.9 | 8 | 3 | 34,426 / 63,019 | 35,164 / 19,355 | 109,825 / 73,749 | 151,964 |
| 20261223_130637_mini_structured_family | structured | deepseek-v4-flash | mini-v1 | persona_family-v1 | 94.7 | 93.3 | 4 | 1 | 30,033 / 68,302 | 37,610 / 13,465 | 97,640 / 71,741 | 149,410 |
