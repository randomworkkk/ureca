# Long-term memory

## User profile
- Name: Lin.
- Advisor: Prof. Wang (senior professor); formal email etiquette required: salutation "Dear Prof. Wang", closing "Best regards", signed "Lin".
- Communication preference: likes **short replies**; long messages cause stress. Keep responses concise. (Reiterated 2026-10-13 after a longer answer, and again **2026-12-14** after an over-long contrastive-learning explainer — err on the side of brevity by default; a few bullets max.)
- Reading capacity: wants at most **3–5 paper recommendations at a time** ("I can't keep up with more") — always include an arXiv link and whether code is open-source (GitHub link, or state none). Prefers full, clickable `https://arxiv.org/abs/…` URLs over bare IDs when listing papers.
- Lab context: most lab members (including Prof. Wang) are computer-vision researchers unfamiliar with LLM agents — explain agent/LLM jargon in plain terms when relevant.
- Conceptual questions asked so far (keep explanations short): contrastive learning (2026-12-14) — positives/negatives from augmentations, InfoNCE loss, no labels, CLIP = image–text version, MoCo queue + momentum encoder; needs good augmentations and large batches. Offered papers on it — offer still open.
- Diet: **vegetarian, no fish** (also avoid fish sauce/fish-paste mock meats; broth must not be fish- or meat-based). Unknown whether eggs/dairy are OK — asked repeatedly (last 2026-11-09), still not answered.
- Location/dining: lives **on campus**, usually eats around the **east gate**; **does not cook** — canteen or takeout only. Typical budget **60–100 RMB per person** when eating out, but everyday solo meals should be **~25 RMB per meal** (stated 2026-10-24). Specific campus/city still unknown (asked several times; needed before naming actual restaurants/stalls).
- Presentation preference: when given a plan/schedule, wants it as a **table** and wants a **"Plan B" alternative for every item** (for crowded gym / limited time / unavailable dish / slipped task), as requested 2026-10-17, 2026-10-24, 2026-10-30, and again 2026-11-02 for the paper milestones.
- Daily rhythm (stated 2026-11-02): **research/writing in the mornings, evenings free for the gym.** Mornings are never used for training; evenings are gym-protected (paper work is never moved into an evening — shift to Thu/Sat morning instead).

## Fitness / training
- Started going to the gym around 2026-10-17. Stats: **175 cm, 68 kg, ~17% body fat**. Goal: **lean muscle gain**.
- Schedule: can only train **in the evenings** — **mornings are reserved for research**. So plans must be evening-based.
- Current setup (given 2026-10-17): 3 full-body lifting evenings/week (Mon/Wed/Fri), Tue optional 25–30 min easy cardio + stretch, Thu rest/walk, weekend one optional cardio+core; every row has a Plan B (machine/bodyweight swap or shortened 2-set version).
- Progression rule: add smallest increment (~2.5 kg) when top of rep range is hit on all sets; no training to failure in the first month; 5 min warm-up + one light set per exercise.
- Nutrition guidance given: ~**110–135 g protein/day** vegetarian (dal, paneer, tofu, soya, curd, whey); slight surplus ~**+200 kcal** for lean gain.
- Open questions: whether gym is **bodyweight-only** (assumed dumbbells + basic machines); whether he wants weekly weight logging (offered, unanswered).

## Weekly work rhythm (given 2026-11-02)
| Day | Morning (research/writing) | Evening |
|---|---|---|
| Mon | Deep work block 1 — writing/experiments | Gym (full-body) |
| Tue | Deep work block 2 | Optional easy cardio + stretch |
| Wed | Deep work block 3 | Gym (full-body) |
| Thu | Light: reading, captions, admin | Rest / walk |
| Fri | Deep work block 4 — week's main push | Gym (full-body) |
| Sat | Optional 1–2 h catch-up | Optional cardio + core |
| Sun | Off | Off |
- Plan B if a morning is eaten: move that block to **Thu or Sat** (never the evening). If two mornings are lost in a week, drop the lowest-priority task — never the experiment or the draft.
- Roughly 4 deep-work mornings/week ≈ 12–14 sessions between 1–18 Dec, enough for draft → revise → polish.

## Food / meal plans
- Canteen taste feedback (2026-10-28): **tofu curry rice = good**, a solid protein go-to; **mushroom noodles = far too oily, never again**. General dislike of oily/dry-fried dishes — check for oil pooling.
- Safe default lunch picks: tofu curry rice; cold tofu + veg dish + rice; tomato-tofu over rice. Plan B: veg dumplings (ask for no chili oil) + soy milk.
- Week plan given 2026-10-24 (Fri–Thu) for ~25 RMB/meal, no cooking, veg + no fish, in **canteen/takeout categories only** (no named shops, since campus/city unknown). Structure: breakfast ~8–12 RMB (soy milk + veg bun + fruit; Plan B congee + cold tofu/veg); lunch/dinner mostly 15–22 RMB, takeout 20–25; staples recycled across days: tomato-tofu, mushroom greens, potato shreds, di san xian, veg dumplings, vegan mapo tofu, veg malatang in tomato/veg broth, tomato-veg noodles, congee, cold tofu.
- **Re-issued 2026-11-09** (canteen week, Mon 9 – Sun 15 Nov), same constraint set, table format with lunch/dinner/Plan B per day: Mon tofu curry rice / tomato-tofu + greens; Tue cold tofu + veg + rice / veg dumplings + soy milk; Wed tomato-veg noodles / tofu curry rice; Thu di san xian + rice / greens + tofu + rice (ask less oil); Fri vegan mapo tofu + rice / veg malatang in tomato-veg broth; Sat potato shreds + cold tofu + rice / veg dumplings + soy milk; Sun tofu curry rice / congee + cold tofu + veg. Breakfast standing order: soy milk + veg bun + fruit (~10), Plan B congee + cold tofu.
- Standing order phrase to use: **"No fish sauce, no fish/meat broth; plain tofu — not fish-paste mock meat."**
- Key caveat stressed (again 2026-11-09): 25 RMB meals alone likely won't hit 110–135 g protein/day — add 1–2 cheap protein extras daily (soy milk, cold tofu, curd if dairy OK, egg only if eggs OK).

## Research
- Topic: multimodal (image-and-text) agents that "think with images" — agents built on LLMs that plan and take multi-step actions, reasoning over visual information throughout the process rather than describing an image once.
- Current need: framing this research direction for a computer-vision audience; seeking Prof. Wang's perspective.
- Recommended reading list, batch 1 (given 2026-10-09), covering the space beyond caption-then-text:
  - Visual Sketchpad (2024) — draws/annotates intermediate visual state while reasoning; closest match to the framing. arXiv 2406.09403; code github.com/Yushi-Hu/VisualSketchpad.
  - ViperGPT (2023) — visual reasoning as generated Python calling perception modules ("code as action"). arXiv 2303.08128; code github.com/cvlab-columbia/viper.
  - Set-of-Mark Prompting (2023) — numbered overlay marks so the model can point/act on regions. arXiv 2310.11441; code github.com/microsoft/SoM.
  - CogAgent (2023) — high-res VLM as GUI agent; perception–action loop over screenshots. arXiv 2312.08914; code github.com/THUDM/CogAgent.
  - VisualAgentBench (2024) — benchmark suite for visually grounded agents; useful for justifying evaluation setup. arXiv 2408.06327; code github.com/THUDM/VisualAgentBench.
- Recommended reading list, batch 2 (given 2026-10-21) — specifically on **calling tools / acting on screenshots** rather than only reasoning over pixels:
  - SeeAct (2024) — must ground a decision to an on-screen element before acting; clearest "look → pick → act" loop. https://arxiv.org/abs/2401.01614 · code github.com/OSU-NLP-Group/SeeAct
  - ShowUI (2024) — lightweight UI agent outputting click coordinates directly from screenshots; reference for action-space design. https://arxiv.org/abs/2411.17465 · code github.com/showlab/ShowUI
  - AGUVIS (2024) — GUI agents as a unified perception–action policy; supports the "pure-vision" position. https://arxiv.org/abs/2412.04454 · code github.com/OpenGVLab/AGUVIS
- Caveat: these IDs/links came from memory with no internet access — verify by clicking before citing. Knowledge coverage thins after 2024; 2025 work would require a fresh search.
- Open: offered to slot batch 2 into the existing reading order — awaiting Lin's preference. Also offered (2026-12-14) one or two contrastive-learning / CLIP papers as background — unanswered.

## Talk prep — lab group meeting, 30 Nov 2026 — **DONE**
- Lin gave a **20-minute talk at the lab group meeting on 30 Nov 2026**; two rehearsals were planned (16/17 Nov and 23/24 Nov). **Talk has now happened (confirmed 2026-12-04)** — no further rehearsal or prep slots needed; the week's load is entirely paper.
- Title/framing used: "Thinking with images: agents that see, act, and re-check" — hook (most systems "look once, then talk") → plain-language setup (LLM agent = observe→act loop; VLM links text and images) → three ways of thinking with images (annotate intermediate state = Visual Sketchpad; call perception tools/code = ViperGPT; ground actions on screen = SeeAct/ShowUI) → what to measure (task success, grounding accuracy, steps/cost, error compounding; VisualAgentBench) → open problems where CV matters (grounding, spatial reasoning, OCR, visual token cost, memory) → his framing (one research question + smallest useful experiment, 2 discussion questions) → Q&A with backup slide.
- **Outcome to remember: talk feedback requires adding a second dataset to the workshop paper.**

## Workshop paper — due 20 Dec 2026
- Lin is **submitting a workshop paper due 20 Dec 2026**. Milestone plan given 2026-11-02 as a 9-row table (every row with a Plan B), revised twice (protect the 30 Nov talk; fit morning-research/evening-gym rhythm); the talk is now done so its protected slots are free.
- **Update 2026-12-04:** scope grew — a **second dataset (from the talk feedback)** must be added. Milestone #6 "complete full draft by 4 Dec" therefore no longer closes today; sequenced as launch-run-then-draft-around-it:
  1. **Fri 4 Dec morning** — pick dataset #2 and launch the run (needs compute time); draft every section except that results table. Plan B: 30-min decision between two candidates, start the cheaper one, draft as-is.
  2. **Sat 5 Dec morning (1–2 h)** — check results, add the table + one paragraph, finish remaining sections. Plan B: 45 min, table only, prose Monday.
  3. Fri/Sat evenings — gym / optional cardio as usual; Sun 6 Dec off (15-min look at numbers max, no edits).
  4. **Wed 9 Dec — send draft to Prof. Wang with dataset #2 included** (still inside the 7–11 Dec window; no slip). Plan B: no reply by 9 Dec → 3-line summary + specific asks.
- Earlier milestone table (still the skeleton):
  1. 2–6 Nov — lock the claim (one-sentence contribution, page limit, anonymity/format rules, venue details). Plan B: narrowest existing result becomes the claim.
  2. 9–13 Nov — freeze scope + experiment list (main result + max 2 ablations) and **launch the main experiment**. Plan B: main result only, ablations → future work.
  3. 16–20 Nov — related-work reading, sketch figures/tables; storyboard + slides. Plan B: 8–10 references only.
  4. 23–27 Nov — reference list, captions, check results; Rehearsal 2 + cleanup. Plan B: zero paper work, buffer absorbs it.
  5. 30 Nov — lab talk; reuse as the paper's story skeleton (done).
  6. **1–4 Dec — full draft** → now extended into 5–9 Dec because of dataset #2.
  7. 7–11 Dec — send draft to Prof. Wang, revise on comments (now targeted 9 Dec).
  8. 14–17 Dec — polish: references, appendix, figures, anonymization check. Plan B: freeze content 16 Dec, formatting only after.
  9. **18 Dec** — submit (internal deadline, 2-day buffer). Plan B: submit 19 Dec, drop optional extras.
- **2026-12-07:** drafted a short email to the workshop organizers asking whether the **[X]-page limit includes references** (and whether appendices/supplementary are handled separately), opening with a one-line description of the submission: "multimodal agents that 'think with images' — LLM-based agents that reason over visual information throughout multi-step tasks, rather than describing an image once up front." Draft only — not sent from here; page limit still unconfirmed.
- Open questions (asked repeatedly, still unanswered): the workshop's **page limit** and whether review is **anonymous**; and whether this paper is the **same work as the 30 Nov talk** or a separate project.

## Meetings with Prof. Wang
- Earlier thread: formal email requesting a 30-minute meeting the week of 12–16 Oct 2026 (slots offered: Tue 13 Oct 10:00–10:30; Wed 14 Oct 14:00–14:30; Thu 15 Oct 11:00–11:30). Past/resolved.
- **2026-11-05:** a meeting scheduled **Thursday this week** was requested to move to **Friday 6 Nov 2026 at the same time**; formal email drafted (subject "Request to move this week's meeting from Thursday to Friday"). Not confirmed as sent; outcome unknown.
- Next known touchpoint: draft with dataset #2 to Prof. Wang around **Wed 9 Dec 2026** (no confirmation that it was sent; ask if needed).

## Active task
- (2026-12-14) Live priority: workshop paper due 20 Dec with the **second dataset** — now in the 14–17 Dec polish window (references, appendix, figures, anonymization), freeze content by 16 Dec, submit by/around **18 Dec**; keep mornings for work, evenings for gym, Sunday off.
- Still open: whether the 9 Dec draft was sent to Prof. Wang; workshop paper **page limit** and **anonymity** rules; whether it is the **same work** as the 30 Nov talk; eggs/dairy status and campus/city for food planning; the pending contrastive-learning paper offer.

## Environment / tooling notes
- No internet access in this assistant context: cannot look up live listings, restaurant names, or verify links; give category-level guidance and ask for the missing detail instead. Also cannot send email — drafts are for Lin to copy and send.