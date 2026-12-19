## User
- Name: Lin. Advisor: Prof. Wang (senior faculty); meets with Prof. Wang regularly (roughly weekly, often Thursdays — e.g. a meeting was scheduled Thu 5 Nov 2026).
- Lab is mostly computer-vision researchers who don't know LLM agents — explain agent jargon when writing to them.
- Research direction: multimodal agents that "think with images."
- Communication preference: likes short replies; long messages stress them out. Keep answers brief (e.g., max ~3-5 paper recommendations at a time; short bulleted lists are ideal). Reiterated this on 2026-10-13 after a longer answer.
- Format preference: likes tables where every item has a "Plan B" alternative (applies to training plans, day plans, meal plans, paper plans).
- Diet/lifestyle: vegetarian and does not eat fish (avoid fish sauce/seafood paste, oyster sauce 蚝油, dried shrimp 虾皮); lives on campus and usually eats near the east gate; doesn't cook — canteen or takeout only. Meal budget: earlier said dinner budget ~60–100 RMB per person, but on 2026-10-24 asked for a plan at ~25 RMB per meal (use the cheaper number as the working budget). Campus/city not yet shared.
- Canteen taste feedback (2026-10-28): tofu curry rice = favorite/liked ✅; mushroom noodles = too oily, "never again" ❌ (also avoid other oily noodle dishes). Often needs to ask 不要肉末 / 不放蚝油 / 不放虾皮.
- Fitness (started gym 2026-10-17): 175 cm, 68 kg, ~17% body fat; goal = lean muscle gain. Can only train in the evenings — mornings are for research. Beginner. Current gym days: Mon/Wed/Fri full-body.
- Schedule constraint relevant to talks: gym Mon/Wed/Fri evenings; assistant planned talk prep on Tue/Thu evenings to avoid clashes.
- Mornings = research/experiment/writing time; gym and talk prep in the evenings.

## Ongoing tasks
- Workshop paper due Sun 20 Dec 2026 (announced 2026-11-02; page limit and whether topic = "thinking with images" not yet confirmed).
  - Milestone plan (given 2026-11-02, submit 2 days early):
    - Nov 2–8: lock idea + 1 key experiment; paper outline (Plan B: narrow to one dataset/task)
    - Nov 9–15: baselines running; draft Intro + Related Work reusing reading list (Plan B: cite reported baseline numbers instead of rerunning)
    - Nov 16–22: main experiments, alongside talk slides Nov 16 and Rehearsal 1 Nov 19 (Plan B: run on smaller subset)
    - Nov 23–29: Method + first Results draft, alongside Rehearsal 2 Nov 26 (Plan B: method only, push Results to next week)
    - Nov 30–Dec 6: Lab talk Nov 30 → use feedback; full draft by Dec 6 (Plan B: Dec 8)
    - Dec 7–13: send draft to Prof. Wang Dec 7; figures + 1 ablation (Plan B: swap ablation for qualitative examples)
    - Dec 14–20: revise, format/page check, submit Dec 18 (Plan B: Dec 19)
  - Tips given: do experiments + writing in mornings; talk figures can double as paper figures; give Prof. Wang ≥1 week to review.
  - Progress (2026-11-20): DeepEyes baseline reproduced but ~3 points below the paper's reported number (suspects fewer RL steps and/or different eval settings; still checking); ablation on the image-cropping / zoom tool started, results expected soon. Asked Prof. Wang whether a 3-point gap is acceptable for the workshop paper or should be closed first. Next week: finish ablation, try to close the gap, keep drafting.
  - Workshop program description (2026-12-07): organisers asked for 2-3 sentences per paper. Assistant drafted email (Subject: "Program description – [Paper title] (Submission #[ID])"; casual greeting "Hi [Organiser name / Workshop organisers]"; sign-off "Lin" + [Affiliation]) with blurb: multimodal models often miss small details (fine text, small objects) in high-res images; we study agents that "think with images" by actively zooming into/re-inspecting regions while reasoning, building on RL approaches like DeepEyes; ablations on the image-cropping/zoom tool show [key finding] on [benchmark(s)]. Placeholders left for title, authors, submission ID, main result, benchmark names. Suggest Prof. Wang also glance at it when he reviews today's draft.
- Lab group talk on Mon 30 Nov 2026: 20 minutes, topic assumed to be Lin's "thinking with images" agents research (awaiting confirmation). Lin wants 2 rehearsals before then.
  - Draft outline (given 2026-10-30): 0–2 Hook (failure case: model misses small text in high-res image; Plan B: V* example figure); 2–5 Jargon primer (agent = LLM solving a task in steps, choosing tools like crop/zoom/detect; thinking with images = inspecting/editing the image while reasoning; Plan B: one diagram, no text slides); 5–9 2023 tools → text (VisProg, ViperGPT, MM-REACT; Plan B: only VisProg); 9–14 Now tools → images (DeepEyes, Pixel Reasoner; model zooms/re-inspects; RL = reinforcement learning, trial and error, teaches when to look closer; Plan B: only DeepEyes); 14–18 My direction (idea + 2–3 open questions; Plan B: cut to 1 question); 18–20 Wrap + Q&A (takeaway: "From scripted programs to agents that actively look"; Plan B: skip recap, go straight to Q&A).
  - Prep timeline (Tue/Thu evenings): slides draft Mon Nov 16 (Plan B Wed Nov 18); Rehearsal 1 Thu Nov 19 (Plan B Sat Nov 21); Rehearsal 2 Thu Nov 26 (Plan B Sat Nov 28); talk Mon Nov 30.
  - Next step offered: draft slide titles once topic confirmed.
- Email style to Prof. Wang — CHANGED 2026-11-20: Prof. Wang said formal emails are unnecessary. Lin wants all future emails casual: greeting "Hi Prof. Wang", short bullet points for content, sign off "Lin" (no "Dear"/"Best regards"). Still keep them short; use [brackets] for unknown numbers/days.
  - Weekly update drafted 2026-11-20 in this style (Subject: Weekly update): DeepEyes baseline reproduced ([X]% on [benchmark], ~3 pts below paper's [Y]%, suspected causes: fewer RL steps / different eval settings), ablation on image-cropping tool started (results by [day]), next week plan, and a question on whether the 3-point gap matters for the workshop paper. Awaiting Lin's numbers and day.
  - (Superseded) Formal email convention earlier used: "Dear Prof. Wang" / "Best regards, Lin" — no longer needed.
  - Earlier formal drafts (Oct–Nov 2026): meeting-request email asking for a 30-min meeting on research direction (sample slots Mon Oct 12 2–4 p.m., Wed Oct 14 10 a.m.–12 p.m., Thu Oct 15 1–3 p.m.); reschedule email (2026-11-05) asking to move that week's meeting from Thu Nov 5 to Fri Nov 6 with backup Mon Nov 9.
- Weekly gym plan given 2026-10-17 for Mon Oct 19 – Sun Oct 25 (evenings):
  - Mon Full Body A: goblet squat 3×10, DB bench press 3×10, lat pulldown 3×10, plank 3×30s (Plan B: bodyweight squat 3×15, push-ups 3×max, seated cable row 3×10, dead bug 3×10)
  - Tue light cardio 25–30 min (Plan B: 15-min walk + 10 min stretching)
  - Wed Full Body B: DB Romanian deadlift 3×10, overhead DB press 3×10, seated cable row 3×10, glute bridge 3×12 (Plan B: band hip hinge, pike push-up, DB one-arm row, glute bridge)
  - Thu rest/mobility 15 min stretching; Fri repeat Full Body A; Sat optional sport/30-min cardio; Sun rest.
  - Rules: start light, ~2 reps in reserve, rest 60–90 s, 45–60 min sessions, finish 2–3 h before bed.
  - Nutrition: ~110–130 g protein/day (tofu, eggs, Greek yogurt, milk/soy milk, whey), +200–300 kcal surplus, target ~0.25 kg/week gain. Assistant offered to plan next week's progression (not yet requested as of 2026-10-28).
- Meal plan given 2026-10-24 for Mon Oct 26 – Sun Nov 1 (~25 RMB/meal, canteen/takeout only):
  - Daily: breakfast ~10 RMB (2 boiled/tea eggs + large soy milk + 包子 or corn); snack ~5–8 RMB (Greek yogurt or milk; whey after gym).
  - Mon (gym): lunch tomato-egg + 素鸡 + rice; dinner (big) 家常豆腐 + egg + greens + extra rice. Plan B: takeout 素食饭 with extra egg.
  - Tue: 腐竹/豆干 stir-fry + greens + rice; egg fried rice + cold tofu. Plan B: 麻辣烫 (tofu, 腐竹, egg, greens).
  - Wed (gym): 宫保豆腐 + rice; dinner (big) egg noodles + tofu side + extra egg. Plan B: 黄焖素菜饭 + extra egg.
  - Thu (updated 2026-10-28, rest day): lunch **tofu curry rice + 1 egg** (Plan B: meatless mapo tofu + rice, 不要肉末), protein boost 卤蛋/豆干 or soy milk/yogurt; avoid mushroom noodles. Dinner as originally planned: veg dumplings (~15 RMB) + soy milk. Plan B: 素炒饭 + 卤蛋.
  - Fri (gym): tomato-egg + 毛豆 + rice; (big) 麻辣香锅 (tofu, 腐竹, mushroom, potato) + rice. Plan B: canteen 2 veg + 1 tofu + egg.
  - Sat: 素面 + 2 eggs; takeout 轻食碗 (tofu/egg). Plan B: repeat any canteen lunch.
  - Sun: 素炒饭 + 豆干; veg dumplings + egg custard (no 虾皮). Plan B: 麻辣烫.
  - Totals ~110–120 g protein, ~70–80 RMB/day. Warnings: ask for vegetarian 麻婆豆腐/家常豆腐 (often minced pork); request 不放蚝油/虾皮.
- Meal plan given 2026-11-09 for Mon Nov 9 – Sun Nov 15 (~25 RMB/meal, vegetarian, no fish/seafood):
  - Mon (gym): lunch tofu curry rice + egg ✅; dinner 家常豆腐 + egg + greens + extra rice. Plan B: 素食饭 + extra egg.
  - Tue: lunch 番茄炒蛋 + 素鸡 + rice; dinner veg dumplings + soy milk. Plan B: 麻辣烫 (tofu, 腐竹, egg, greens).
  - Wed (gym): lunch 宫保豆腐 + rice; dinner 麻辣香锅 (tofu, 腐竹, potato) + rice. Plan B: 2 veg + 1 tofu + egg.
  - Thu: lunch 腐竹/豆干 stir-fry + greens + rice; dinner tofu curry rice ✅. Plan B: meatless mapo tofu + rice.
  - Fri (gym): lunch 番茄炒蛋 + 毛豆 + rice; dinner 黄焖素菜饭 + 2 eggs. Plan B: 素食饭 + extra egg.
  - Sat: lunch egg fried rice + cold tofu; dinner takeout 轻食碗 (tofu/egg). Plan B: repeat any lunch.
  - Sun: lunch 素炒饭 + 卤蛋; dinner veg dumplings + 蒸蛋. Plan B: 麻辣烫.
  - Daily: breakfast 2 eggs + soy milk + 包子 (~10 RMB); snack Greek yogurt or milk, whey after gym. Always ask 不要肉末/不放蚝油/不放虾皮; avoid mushroom noodles and other oily noodles.

## Recommended reading (given 2026-10-09; links unverified — assistant cannot browse, may be newer 2026 papers)
- V*: Guided Visual Search as a Core Mechanism in Multimodal LLMs (Wu & Xie, 2023) — https://arxiv.org/abs/2312.14135 — code: https://github.com/penghao-wu/vstar
- Visual Sketchpad: Sketching as a Visual Chain of Thought (Hu et al., 2024) — https://arxiv.org/abs/2406.09403 — code: https://github.com/Yushi-Hu/VisualSketchpad
- DeepEyes: Incentivizing "Thinking with Images" via RL (2025) — https://arxiv.org/abs/2505.14362 — code: https://github.com/Visual-Agent/DeepEyes (assistant's top pick: most recent, closest to agent direction)
- Pixel Reasoner: Pixel-Space Reasoning with Curiosity-Driven RL (2025) — https://arxiv.org/abs/2505.15966 — code: https://github.com/TIGER-AI-Lab/Pixel-Reasoner

## Recommended reading — visual tool use foundations (given 2026-10-21; arXiv IDs and links from memory, unverified, all open-source; repos may rely on older GPT-3/ChatGPT APIs)
- VisProg: Visual Programming (Gupta & Kembhavi, CVPR 2023 Best Paper) — arXiv 2211.11559 — https://github.com/allenai/visprog — LLM writes a program calling vision modules up front; fixed plan, can't adapt mid-reasoning.
- ViperGPT (Surís et al., 2023) — arXiv 2303.08128 — https://github.com/cvlab-columbia/viper — generates Python calling vision APIs; crop/locate resemble early "zoom in", but model only sees text results.
- MM-REACT (Yang et al., 2023) — arXiv 2303.11381 — https://github.com/microsoft/MM-REACT — prompted agent loop (think → call OCR/detection → observe); outputs are text, not training-based.
- LLaVA-Plus (Liu et al., 2023) — arXiv 2311.05437 — https://github.com/LLaVA-VL/LLaVA-Plus-Codebase — multimodal model trained to choose/use tools itself; supervised imitation, not trial-and-error RL. Bridges toward DeepEyes-style work.
- Narrative arc for Lin's topic: 2023 tools return text to an LLM → now (DeepEyes, Pixel Reasoner) tools return images (crops/zooms) the model re-inspects, with RL teaching when to look closer. Suggested framing for Prof. Wang: "Visual tool use evolved from scripted programs to agents that actively look at images during reasoning."

## Practical notes
- Assistant cannot browse the web or look up local restaurants; for local recommendations, ask for campus/city and suggest search keywords (e.g., Dianping "素食" + price filter).
- Offered again on 2026-10-24: if Lin shares their campus, assistant can suggest search keywords for places near the east gate.
- Meal advice convention: Lin responds well to quick canteen lunch picks in a Pick/Plan B table at ~25 RMB, with an explicit "avoid" line for disliked dishes.
- Email convention for Prof. Wang: now casual (see above) — "Hi Prof. Wang", bullet points, sign off "Lin"; keep short, [brackets] for unknowns. Same casual, brief style drafted for external emails (e.g. workshop organisers) on 2026-12-07.
- Lin's baseline results: DeepEyes reproduction is ~3 points under the paper's reported score (as of 2026-11-20).
- Workshop program description draft (2026-12-07) awaits Lin's paper title, authors, submission ID, key finding and benchmark names.