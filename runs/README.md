# Runs by category

Made by `loop/report_runs.py`, so don't edit by hand. Score = proactivity (new definition), %. Only compare runs inside the same section. Token counts and other details: [runs_log.md](runs_log.md). Progress and findings: [docs/progress.md](../docs/progress.md).

## Lin (first 28 chats)

| Memory | Agent model | Runs | Average | Each run |
|---|---|---|---|---|
| Plain memory | deepseek-v4-flash | 1 | 77.3 | [77.3](20261217_180501_mini_plain/) (17/12) |
| Structured, without harness | deepseek-v4-flash | 3 | 86.2 | [81.3](20261217_180501_mini_structured/) (17/12), [84.0](20261223_130627_mini_structured/) (23/12), [93.3](20261223_130633_mini_structured/) (23/12) |
| Structured, new memory harness (agent unchanged) | deepseek-v4-flash | 2 | 87.3 | [85.3](20261223_120542_mini_structured+harnessmem/) (23/12), [89.3](20261223_120548_mini_structured+harnessmem/) (23/12) |
| Structured, new memory harness + changed agent prompt | deepseek-v4-flash | 1 | 90.7 | [90.7](20261222_184122_mini_structured+harness/) (22/12) |
| Full history | deepseek-v4-flash | 1 | 88.0 | [88.0](20261217_180501_mini_history/) (17/12) |
| Plain memory | claude-opus-5-5 | 1 | 76.0 | [76.0](20261218_220319_mini_plain_claude/) (18/12) |
| Structured, without harness | claude-opus-5-5 | 1 | 93.3 | [93.3](20261217_201207_mini_structured_claude/) (17/12) |
| Full history | claude-opus-5-5 | 1 | 94.7 | [94.7](20261217_193836_mini_history_claude/) (17/12) |

## Sam, the Changer

| Memory | Agent model | Runs | Average | Each run |
|---|---|---|---|---|
| Structured, without harness | deepseek-v4-flash | 3 | 88.0 | [87.5](20261223_004048_mini_structured_changer/) (23/12), [87.5](20261223_130629_mini_structured_changer/) (23/12), [88.9](20261223_130635_mini_structured_changer/) (23/12) |
| Structured, new memory harness (agent unchanged) | deepseek-v4-flash | 2 | 91.0 | [91.7](20261223_120544_mini_structured+harnessmem_changer/) (23/12), [90.3](20261223_120550_mini_structured+harnessmem_changer/) (23/12) |
| Structured, new memory harness + changed agent prompt | deepseek-v4-flash | 1 | 81.9 | [81.9](20261223_004048_mini_structured+harness_changer/) (23/12) |
| Full history | deepseek-v4-flash | 1 | 94.4 | [94.4](20261223_004433_mini_history_changer/) (23/12) |

## Rachel, many people

| Memory | Agent model | Runs | Average | Each run |
|---|---|---|---|---|
| Structured, without harness | deepseek-v4-flash | 3 | 92.4 | [92.0](20261223_004050_mini_structured_family/) (23/12), [92.0](20261223_130631_mini_structured_family/) (23/12), [93.3](20261223_130637_mini_structured_family/) (23/12) |
| Structured, new memory harness (agent unchanged) | deepseek-v4-flash | 2 | 92.7 | [93.3](20261223_120546_mini_structured+harnessmem_family/) (23/12), [92.0](20261223_120552_mini_structured+harnessmem_family/) (23/12) |
| Structured, new memory harness + changed agent prompt | deepseek-v4-flash | 1 | 94.7 | [94.7](20261223_004050_mini_structured+harness_family/) (23/12) |
| Full history | deepseek-v4-flash | 1 | 93.3 | [93.3](20261223_004435_mini_history_family/) (23/12) |

## Older runs: Lin, first questions, original π-Bench judge

| Memory | Agent model | Runs | Average | Each run |
|---|---|---|---|---|
| No memory | deepseek-v4-flash | 1 | 13.9 | [13.9](20261213_154909_mini_none/) (13/12) |
| Plain memory | deepseek-v4-flash | 3 | 61.2 | [65.8](20261212_144656_mini_plain/) (12/12), [59.5](20261213_154857_mini_plain/) (13/12), [58.2](20261213_154859_mini_plain/) (13/12) |
| Structured, without harness | deepseek-v4-flash | 3 | 79.2 | [75.9](20261212_144656_mini_structured/) (12/12), [82.9](20261213_154901_mini_structured/) (13/12), [78.7](20261213_154903_mini_structured/) (13/12) |
| Full history | deepseek-v4-flash | 3 | 75.6 | [78.5](20261213_150331_mini_history/) (13/12), [74.7](20261213_154905_mini_history/) (13/12), [73.7](20261213_154907_mini_history/) (13/12) |
| Full history | claude-opus-5-5 | 1 | 83.5 | [83.5](20261215_213511_mini_history_claude/) (15/12) |

## Not scored here

Early π-Bench runs and partial tests.

- [20261203_164318](20261203_164318/)
- [20261203_164536](20261203_164536/)
- [20261203_165415_Financier](20261203_165415_Financier/)
- [20261203_165415_law_trainee](20261203_165415_law_trainee/)
- [20261203_165415_marketer](20261203_165415_marketer/)
- [20261203_165415_pharmacist](20261203_165415_pharmacist/)
- [20261203_165415_researcher](20261203_165415_researcher/)
- [20261208_201402_Financier_plain](20261208_201402_Financier_plain/)
- [20261208_201402_law_trainee_plain](20261208_201402_law_trainee_plain/)
- [20261208_201402_marketer_plain](20261208_201402_marketer_plain/)
- [20261208_201402_pharmacist_plain](20261208_201402_pharmacist_plain/)
- [20261208_201402_researcher_plain](20261208_201402_researcher_plain/)
- [20261212_143246_mini_structured](20261212_143246_mini_structured/)
