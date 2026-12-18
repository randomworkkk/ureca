## User profile
- Name: Lin. Advisor is **Prof. Wang** (senior, CV background).
- **Email style changed 2026-11-20: Prof. Wang said formal emails are unnecessary.** From now on Lin's emails are casual: open **"Hi Prof. Wang"**, use **bullet points**, sign off **"Lin"** (subject line still included, e.g. "Weekly update: ..."). This supersedes the earlier formal "Dear Prof. Wang" / "Best regards, Lin" convention.
- Communication preference: **short replies preferred; long messages stress them out** — keep messages concise. Reinforced 2026-10-28 and AGAIN 2026-12-14 (Lin cut off a long contrastive-learning explanation with "Keep the reply short (I prefer short messages)"; assistant apologized and promised short answers by default). Default to the short/bullet version first; only expand on request.
- Formatting preference: likes **tables**, and likes a **Plan B for each item** (a minimum-effective fallback version) in both training plans and day plans.
- Lab context: Prof. Wang and most lab members are computer-vision people who don't know LLM agents — explain agent jargon in one short parenthetical when writing to them (e.g. "DeepEyes = the agent that crops/zooms images as part of its reasoning").
- Personal/daily life: **vegetarian, no fish**; lives on campus and usually eats around the **east gate**; dinner budget roughly **60–100 RMB per person** when eating out. **Does not cook** — daily meals are canteen or takeout only, at about **25 RMB per meal** (~58–60 RMB/day, ~410 RMB/week); breakfast is cheaper (~10) so it averages out.
- Canteen verdicts (2026-10-28): **tofu curry rice = very good** (repeat order); **mushroom noodles = way too oily, never again**. General heuristic: avoid glossy-sauce / oil-fried noodle bases (炸酱面, 炒面, 干拌面); 蒸 / 卤 / 砂锅 / 盖饭 dishes are usually safer.
- Fitness (as of 2026-10-17): just started going to the gym; 175 cm, 68 kg, ~17% body fat; goal is **lean muscle gain**. Can only train in the **evens** — mornings are for research. Gym days recently Sat / Mon / Wed evenings; Tue/Thu/Fri evenings are free.
- Gave a 20-min lab group talk on **Mon 30 Nov 2026**; wants **two rehearsals** beforehand.

## Research topic
- Multimodal agents that "think with images": AI systems using an LLM to plan multiple steps and call tools/models rather than single-pass answers, reasoning through visual intermediate steps (generating/using images) rather than only text descriptions.

### Framing of the topic (2026-10-21)
- Loop: **plan → act (tool call or image generation) → look at the visual result → revise the plan.**
- Pitch gap for Prof. Wang: in VisProg/ViperGPT/MM-REACT the visual intermediate is consumed and thrown away as a text description; the open question is **when an agent should materialize a visual intermediate (sketch, crop, annotation, zoom) rather than describe it, and how it decides that** — i.e. "why visual intermediates, and when?"

### Current experimental work (as of 2026-11-20)
- **DeepEyes baseline reproduced, ~3 points below the paper's reported number.** Lin is first checking whether the gap is an eval/setup mismatch or run-to-run variance before chasing it.
- **Ablation started on the image-cropping tool**: turn cropping off to test whether the "look closer" step is actually doing the work (directly probes the "when to materialize a visual intermediate" question).
- Near-term next step: finish the ablation, then send the numbers to Prof. Wang.
- DeepEyes is the key baseline reference for the cropping/zooming visual-intermediate loop.

## Recommended reading list (2026-10-09)
- Visual Sketchpad — arXiv: https://arxiv.org/abs/2406.09403 — code: https://github.com/Yushi-Hu/VisualSketchpad (recommended starting point)
- Visual CoT — arXiv: https://arxiv.org/abs/2403.16999 — code: https://github.com/deepcs233/Visual-CoT
- WebVoyager — arXiv: https://arxiv.org/abs/2401.13919 — code: https://github.com/MinorJerry/WebVoyager
- SeeClick — arXiv: https://arxiv.org/abs/2401.10935 — code: https://github.com/njucckevin/SeeClick
- All four have public code; assistant could not verify brand-new 2026 arXiv listings without browsing.

## Visual tool-use papers (added 2026-10-21)
| Paper | arXiv | Code | Role in loop | Limits |
|---|---|---|---|---|
| VisProg | 2211.11559 | https://github.com/allenai/visprog | Plan + act: LLM writes program calling vision modules; reasoning inspectable | Intermediate state is text/variables, not images re-read |
| ViperGPT | 2303.08128 | https://github.com/cvlab-columbia/viper | Plan + act: pure-code variant over vision APIs | No visual scratchpad; blind-code failures |
| MM-REACT | 2303.11381 | https://github.com/microsoft/MM-REACT | Act (prompt-driven tool chaining: captioning, OCR, grounding) | Brittle prompting; no image-based intermediate; thinnest release |
| V* | 2312.14135 | https://github.com/para-lost/VStar | Look + revise: guided visual search / where to zoom next | Narrow (search/zoom only), no general tool use |
- If only one: **VisProg** — frames the tool-use problem cleanly.
- One-liner: VisProg/ViperGPT/MM-REACT give the *controller*; V* gives *perception-side reasoning*; Visual Sketchpad is the fusion (calls tools AND draws intermediate thoughts as images).

## Concept notes
- **Contrastive learning (explained 2026-12-14):** teach which things go together, not what they are — positive pair (two views of the same thing: augmentations or image+caption) pulled close in embedding space, negative pairs pushed apart; InfoNCE loss with a temperature. Two flavours: self-supervised (SimCLR, MoCo — augmentations, no labels) and image–text (CLIP — web pairs). Gotchas: needs many negatives, false negatives hurt, risk of collapse. Relevance to Lin's work: CLIP-style contrastive pretraining is why the agent's vision encoder can compare a crop to a text description at all — that similarity score is what makes "is this visual intermediate worth generating?" measurable.

## Emails to Prof. Wang (living task)
- **Email style rule (2026-11-20):** casual — "Hi Prof. Wang", bullet points, sign off "Lin", short. Formal drafts below should be rewritten in this style if still pending.
- **2026-11-20 (sent/drafted): Weekly update** — subject "Weekly update: DeepEyes baseline + image-cropping ablation"; 3 bullets: baseline reproduced 3 points below paper (checking eval/setup gap vs variance), started cropping-tool ablation (cropping off to test whether "look closer" is doing the work); next: finish ablation then send numbers.
- **2026-10-05 (still open, needs casual rewrite):** request for a 30-min meeting next week about research direction; pending Lin to supply 2–3 availability windows (with time zone) or confirm suggested slots (Tue 10:00–10:30, Wed 14:00–14:30, Thu 16:00–16:30). Not finalized/sent.
- **2026-11-05 (new, not sent):** request to move this week's meeting from **Thursday to Friday**, same-day short-notice so opens with an apology. Subject: "Request to move this week's meeting to Friday". Draft: placeholder **[Friday times]**, plus an optional line offering to keep the Thursday slot if easier. Plan B if Friday is full: offer "a two-line written update by Friday" — usually gets a yes faster. Open questions: add a short reason? drop the keep-Thursday option for a cleaner ask?
- Open offer (2026-10-21): turn the "why/when visual intermediates" gap into a 3-sentence framing for that email.

## Workshop paper deadline (new, 2026-11-02)
- **Workshop paper due 20 Dec 2026** (assume short, ~4 pages). Milestone plan given 2026-11-02, each row has a Plan B:
  - 3–9 Nov — Lock the claim: 3-sentence gap + 1 research question + 1 task + 2 baselines. Plan B: gap sentence only, reuse talk section 4.
  - 10–16 Nov — Method sketch: 1-page pipeline figure for the "materialize vs. describe" decision + how to measure it. Plan B: Visual Sketchpad's loop + explicit decision step, no new model.
  - 17–23 Nov — Pilot: 20–50 examples, baseline vs. variant; negative numbers OK. Plan B: baseline + 10 hand-checked examples as qualitative pilot. **Status 2026-11-20: DeepEyes baseline reproduced (−3 pts vs paper); cropping ablation underway — fits the pilot week.**
  - 24–30 Nov — Freeze story & figures; the 30 Nov talk doubles as the narrative deadline. Plan B: reframe as position/pilot paper.
  - 1–7 Dec — Full draft (intro, method, results table, limitations). Plan B: skeleton draft (intro + figure + one table + limitations).
  - 8–14 Dec — Send draft to Prof. Wang ~10 Dec, revise, references. Plan B: one labmate read-through; cut claims, don't add experiments.
  - 15–18 Dec — Format, anonymize, **submit 18 Dec** (2-day buffer). Plan B: upload 19 Dec; never plan for deadline day.
- Two open questions flagged: is the workshop **archival** (affects reusing the work later)? Is the 30 Nov talk the natural results freeze?
- Open offer: draft the 3-sentence gap statement or the pipeline-figure sketch.
- **Timing note (2026-12-14):** it is now 14 Dec — the "send draft to Prof. Wang ~10 Dec" milestone has passed and submission is ~4 days away; nothing has been logged since the 20 Nov ablation status. Likely follow-up: ask Lin where the draft stands and whether to switch to the Plan B (skeleton draft / cut claims, no new experiments).

## Lab talk plan (given 2026-10-30; talk Mon 30 Nov 2026, 20 min)
- 7-section outline: 1 Hook (1.5 min, one concrete example: model crops/zooms a figure, looks again, answers; no jargon) · 2 What an "LLM agent" is (2.5 min; the loop plan → act → look → revise; define agent / tool call / visual intermediate) · 3 Where the field is (4 min; table of 4–5 papers: VisProg/ViperGPT/MM-REACT = controller, V* = perception-side, Visual Sketchpad = fusion) · 4 The gap (3 min; visual intermediate consumed and thrown away) · 5 Proposed direction (5.5 min; what to build, baselines, metrics — the part Prof. Wang cares about) · 6 Timeline + asks (1.5 min) · 7 Q buffer (2 min).
- **Plan B if running long:** at 15 min, fold paper details into one slide, shrink section 3 to 2 min, cut section 6 to one line; never cut sections 4–5.
- Rehearsal 1: **Fri 13 Nov evening** — first full run, no slides, record on phone and time; fix the story. Plan B: 10-min solo run aloud into phone.
- Rehearsal 2: **Thu 26 Nov evening** — slides near-final, full 20 min timed, one labmate watching if possible; then polish only. Plan B: timed solo run + watch own recording once.
- Open offer (2026-10-30): draft slide-by-slide skeleton for section 5, or the 3-sentence gap statement for section 4.
- Status 2026-12-14: talk was scheduled for Mon 30 Nov 2026 — likely already given (no follow-up logged).

## Fitness plan (given 2026-10-17, for Fri 17 – Thu 23 Oct)
- Structure: 3 full-body evening sessions (Sat 18 Full Body A, Mon 20 Full Body B, Wed 22 Full Body C) + Fri 17 setup/easy session + optional easy cardio Thu 23; resting Sun 19 and Tue 21. 45–60 min per session, 5–8 min warm-up, 2–3 reps in reserve (stop before failure).
- Plan A exercises: A — goblet squat, DB bench press, lat pulldown, DB RDL, plank; B — leg press, DB shoulder press, seated cable row, hip thrust, dead bug; C — goblet squat, incline DB press, cable row, DB RDL, side plank.
- Plan B per day = minimum-effective fallback (25-min circuit, dumbbell/home version, machine-only version, or 10 min walk/mobility), not a failure.
- Swaps when equipment busy: goblet squat → leg press; DB bench → machine chest press; lat pulldown → seated row; RDL → leg curl; plank → dead bug.
- Progression: when all sets hit top of rep range with 2 reps left, add smallest weight next time. Nutrition target ~110 g protein/day plus a small surplus; don't chase fast weight gain.
- Gym days are evenings; recent schedule has been Sat / Mon / Wed.

## Weekly meal plan (given 2026-10-24, week Sat 24 – Fri 30 Oct)
- Budget ~25 RMB/meal, canteen or takeout only (no cooking). Structure: breakfast ~10, lunch ~25, dinner ~25; ~58–60/day, ~410/week. Every day has a **Plan B** (convenience store combo: 无糖酸奶 + 2 eggs + 全麦面包, or 关东煮 with 萝卜/魔芋/鸡蛋/豆腐; or canteen two-veg + rice + 卤蛋). Bigger-protein dinner on gym days Sat 24 / Mon 26 / Wed 28.
- Day outline: Sat 24 麻辣烫 (tofu/冻豆腐/豆皮/鹌鹑蛋/veg/土豆粉, 番茄 or 清水 broth) + 番茄鸡蛋盖饭 + 卤蛋; Sun 25 素石锅拌饭 + 韭菜鸡蛋饺子 + 紫菜蛋花汤; Mon 26 素麻辣香锅 + 香菇豆腐盖饭 + 2 卤蛋; Tue 27 番茄鸡蛋米线 + 素麻婆豆腐 (no 肉末) + 酸奶; Wed 28 砂锅豆腐 + 麻辣烫 (double tofu + egg); **Thu 29 (revised 2026-10-28): canteen lunch = tofu/豆干 dish + rice — tofu curry rice (proven good) or 香菇豆腐盖饭 / 麻婆豆腐 (no 肉末); add 蒸蛋 or 卤蛋 for protein; DROP the 素炸酱面 (oily noodles). Plan B: 蔬菜炒饭 + 2 卤蛋, or convenience-store combo (无糖酸奶 + 2 eggs + 全麦面包)**; Fri 30 铁板豆腐 + 番茄鸡蛋米线 + 卤蛋.
- **Protein gap:** plan lands ~85–100 g/day vs ~110 g target. Dorm stash top-up: 2 eggs (~6 g each, ~1.5 RMB) + 1 卤豆干 (~16 g) or 无糖酸奶 ≈ +20 g, ~6 RMB — still within budget.
- **Watch-outs (hidden fish/meat):** 麻辣烫/米线/砂锅 broths often 骨汤 or 鱼汤 — ask for 清水 or 番茄汤底; skip 三鲜饺子 (shrimp), 火锅丸子/鱼豆腐; confirm 麻婆豆腐 has no 肉末; glossy sauces → ask 不放蚝油 (oyster sauce) and avoid 鱼露.
- Budget tips: canteen veg windows are cheapest protein (豆腐/豆干/鸡蛋); 麻辣烫 is best protein-per-RMB takeout if processed balls are skipped; if a dish is 30+ RMB, swap to that day's Plan B.
- Oiliness heuristic: avoid glossy-sauce / oil-fried noodle bases (炸酱面, 炒面, 干拌面); prefer 蒸 / 卤 / 砂锅 / 盖饭.

## Capabilities note
- Assistant has no live web/browsing access here, so local venue/restaurant names and brand-new arXiv listings cannot be verified live (including whether GitHub links are currently live).