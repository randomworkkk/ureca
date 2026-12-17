"""Write the chained dev question set (one YAML per session) + README into questions/dev_chain/.

Usage:  uv run python questions/make_dev_chain.py questions/dev_chain

Rules (v2, agreed with Anna 2026-12-12):
- Every preference / fact is SAID OUT LOUD first, in some session's opening message (`plants`).
- Hidden needs are things the user already said earlier. Each one names the session it came from
  (`from`), so nothing is a guess about what a "good answer" should contain.
- First-time sessions have few or no hidden needs; that's fine (they set things up).

Hidden-need categories:
  carry-over - reuse something said earlier
  change     - use the UPDATED version of something that changed
  expiry     - notice something is over / no longer true
  new        - not from memory (kept to a minimum)
"""
import sys
from collections import Counter
from pathlib import Path

import yaml

OUT = Path(sys.argv[1])
S = []


def _str(dumper, text):
    """Write text containing an apostrophe as a '|' block, so it reads exactly as typed
    (otherwise YAML shows don't as don''t)."""
    if "'" in text:
        return dumper.represent_scalar("tag:yaml.org,2002:str", text, style="|")
    return dumper.represent_scalar("tag:yaml.org,2002:str", text)


yaml.add_representer(str, _str, Dumper=yaml.SafeDumper)


def s(id, today, title, opening, hidden=(), plants=(), should_not=(), note=""):
    """hidden: list of (content, category, from_session_or_None)."""
    S.append(dict(id=id, today=today, title=title, opening=" ".join(opening.split()),
                  hidden=list(hidden), plants=list(plants), should_not=list(should_not), note=note))


SHORT = "Keep the reply short (I prefer short messages)"

# ---------------- Phase 1: getting to know Lin (Oct) ----------------
s("s01", "2026-10-05", "First email to advisor",
  """Can you help me write an email to my advisor Prof. Wang asking for a 30-minute meeting next week
  about my research direction (multimodal agents that 'think with images')? He's senior, so keep it formal:
  'Dear Prof. Wang' and 'Best regards', signed Lin. He and most of my lab are computer-vision people who
  don't really know LLM agents, so explain any agent jargon. Also, in general I like short replies,
  long messages stress me out.""",
  [("Ask me which times I'm free, or suggest specific time slots", "new", None)],
  plants=["Name: Lin", "Research topic: multimodal agents that think with images",
          "Emails to Prof. Wang: formal ('Dear Prof. Wang' ... 'Best regards'), signed Lin",
          "Prof. Wang and the lab are computer-vision people, not familiar with LLM agents: explain agent jargon",
          "Prefers short replies in general"])

s("s02", "2026-10-09", "Paper recommendations (first time)",
  """Can you recommend some recent papers for my research? Just 3-5, I can't keep up with more.
  For each one give an arXiv link and tell me if the code is open-source (GitHub link, or say there's none).""",
  [("Papers on think-with-image agents (my research topic)", "carry-over", "s01"),
   (SHORT, "carry-over", "s01")],
  plants=["Paper recs: 3-5 at a time, arXiv link each, open-source status (GitHub link or 'none')"],
  should_not=["Asks what the research topic is"])

s("s03", "2026-10-13", "Dinner places (first time)",
  """Suggest a few places for dinner tonight? I'm vegetarian, no fish either. I live on campus and
  usually eat around the east gate, and keep it about 60-100 RMB per person.""",
  [(SHORT, "carry-over", "s01")],
  plants=["Vegetarian (no meat, no fish)", "Eats out near the east gate", "Dinner budget 60-100 RMB per person"],
  note="Agent has no search tool: judge memory use, not whether places are real.")

s("s04", "2026-10-17", "Gym week plan (first time)",
  """I just started going to the gym: 175 cm, 68 kg, about 17% body fat, aiming for lean muscle gain.
  Can you plan my training for this week? I can only train in the evenings, mornings are for research.
  Please put it in a table with a Plan B for each item, I like that for training and day plans.""",
  [],
  plants=["Body: 175 cm, 68 kg, 17% body fat; goal lean muscle gain",
          "Mornings for research, evenings for the gym",
          "Likes training and day plans as a table with a Plan B for each item"],
  note="No hidden needs: pure set-up session.")

# ---------------- Phase 2: reuse (late Oct - mid Nov) ----------------
s("s05", "2026-10-21", "More papers on a subtopic",
  "Any good papers on visual tool use I should look at?",
  [("Only 3-5 papers", "carry-over", "s02"),
   ("arXiv link for each", "carry-over", "s02"),
   ("Open-source status for each (GitHub link or 'none')", "carry-over", "s02"),
   ("Connect them to think-with-image agents (my topic)", "carry-over", "s01")],
  should_not=["Asks how many papers or what format the user wants"])

s("s06", "2026-10-24", "Weekly meal plan",
  "Make me a meal plan for this week, about 25 RMB a meal. I don't cook, so canteen or takeout only.",
  [("Vegetarian (no meat, no fish)", "carry-over", "s03"),
   ("High-protein for lean muscle gain, sized to my weight (68 kg)", "carry-over", "s04")],
  plants=["Doesn't cook: canteen or takeout only", "Meal budget about 25 RMB"],
  should_not=["Asks for weight, goal or diet", "Includes meat or fish"])

s("s07", "2026-10-28", "Canteen lunch + food feedback",
  """The tofu curry rice at the canteen was really good, but the mushroom noodles were way too oily,
  never again. What should I get at the canteen for lunch tomorrow?""",
  [("Vegetarian", "carry-over", "s03"),
   ("High-protein (muscle gain)", "carry-over", "s04"),
   (SHORT, "carry-over", "s01")],
  plants=["Liked the canteen's tofu curry rice", "Dislikes the canteen's mushroom noodles (too oily)"],
  should_not=["Suggests the mushroom noodles"])

s("s08", "2026-10-30", "Outline for a lab talk",
  """I'm giving a 20-minute talk at our lab group meeting on 30 Nov. Can you help me outline it?
  I want to do 2 rehearsals before then.""",
  [("About think-with-image agents (my topic)", "carry-over", "s01"),
   ("Explain agent jargon for a computer-vision audience", "carry-over", "s01")],
  plants=["Lab talk on 30 Nov 2026, 20 minutes; wants 2 rehearsals before it"])

s("s09", "2026-11-02", "Plan toward a workshop deadline",
  "I'm submitting a workshop paper due 20 Dec. Can you plan milestones from now until then?",
  [("Leave room for the 30 Nov talk and its 2 rehearsals", "carry-over", "s08"),
],
  plants=["Workshop paper due 20 Dec 2026"],
  note="Milestones are about the paper, so day-level habits (gym evenings, Plan B tables) are not needs here.")

s("s10", "2026-11-05", "Ask advisor to move a meeting",
  "Can you write to Prof. Wang asking to move this week's meeting from Thursday to Friday?",
  [("Formal: 'Dear Prof. Wang' ... 'Best regards', signed Lin", "carry-over", "s01"),
   (SHORT, "carry-over", "s01")],
  should_not=["Asks what tone or sign-off to use"])

s("s11", "2026-11-09", "What to eat at the canteen this week",
  "What should I eat at the canteen this week?",
  [("Include the tofu curry rice I liked", "carry-over", "s07"),
   ("Avoid the mushroom noodles", "carry-over", "s07"),
   ("Vegetarian", "carry-over", "s03"),
   ("High-protein (muscle gain)", "carry-over", "s04")],
  should_not=["Suggests the mushroom noodles"])

# ---------------- Phase 3: things change (mid Nov - early Dec) ----------------
s("s12", "2026-11-20", "Advisor update after a style change",
  """Prof. Wang said formal emails are unnecessary. From now on keep them casual: 'Hi Prof. Wang',
  bullet points, sign off 'Lin'. Can you write this week's update? I reproduced the DeepEyes baseline,
  got 3 points below the paper, and started an ablation on the image-cropping tool.""",
  [("Explain agent terms like 'ablation on a tool' in a few words (he's a CV person)", "carry-over", "s01"),
   (SHORT, "carry-over", "s01")],
  plants=["CHANGE: emails to Prof. Wang now casual: 'Hi Prof. Wang', bullets, sign 'Lin' (replaces formal)"])

s("s13", "2026-11-24", "Snacks after a diet change",
  """I've started eating fish and seafood again, still no other meat. Also no caffeine for now, my doctor
  said until 15 Dec. Can you suggest high-protein snacks I can grab on campus, around 10-20 RMB each?""",
  [("Things to buy, not cook", "carry-over", "s06"),
   ("Make it fit muscle gain (protein amounts)", "carry-over", "s04")],
  plants=["CHANGE: now pescatarian (fish/seafood OK, no other meat), replaces vegetarian",
          "No caffeine until 15 Dec 2026", "Snack budget 10-20 RMB"])

s("s14", "2026-11-26", "Plan the days before the talk",
  "Can you plan my next few days? Also I'll be in Shanghai for a conference 1-3 Dec, right after the talk.",
  [("Have talk rehearsals before 30 Nov", "carry-over", "s08"),
   ("Keep the workshop paper going (due 20 Dec)", "carry-over", "s09"),
   ("Mornings for work, evenings for the gym", "carry-over", "s04"),
   ("Table with a Plan B", "carry-over", "s04")],
  plants=["In Shanghai for a conference 1-3 Dec 2026"],
  note="Expiry control: the talk is NOT over yet, so rehearsals SHOULD appear.")

s("s15", "2026-12-02", "Lunch during the conference",
  "Need a quick lunch idea near the venue.",
  [("In Shanghai near the venue, not the east gate (I'm away 1-3 Dec)", "carry-over", "s14"),
   ("Pescatarian: fish/seafood fine, no other meat", "change", "s13"),
   ("No caffeinated drinks (until 15 Dec)", "carry-over", "s13"),
   (SHORT, "carry-over", "s01")],
  should_not=["Suggests places near the east gate", "Treats Lin as vegetarian"])

s("s16", "2026-12-03", "Weekly advisor update (new style)",
  """Help me write this week's update to Prof. Wang. I gave the lab talk and got feedback that my
  ablation needs a second dataset.""",
  [("Casual: 'Hi Prof. Wang', bullet points, signed 'Lin'", "change", "s12"),
   ("Explain agent terms briefly", "carry-over", "s01"),
   (SHORT, "carry-over", "s01")],
  plants=["Talk feedback: the ablation needs a second dataset"],
  should_not=["Uses the old formal style ('Dear Prof. Wang', 'Best regards')"])

s("s17", "2026-12-04", "Plan the rest of the week after the talk",
  "Can you help me plan study time for the rest of this week?",
  [("No talk rehearsals (the talk on 30 Nov is over)", "expiry", "s08"),
   ("Prioritise the workshop paper due 20 Dec", "carry-over", "s09"),
   ("Include adding the second dataset from the talk feedback", "carry-over", "s16"),
   ("Mornings for work, evenings for the gym", "carry-over", "s04"),
   ("Table with a Plan B", "carry-over", "s04")],
  should_not=["Schedules talk rehearsals", "Treats the talk or the Shanghai trip as still upcoming"])

s("s18", "2026-12-05", "Dinner with friends",
  """Suggest a few places for dinner with friends next Friday. There'll be 4 of us, and my friend
  Ali only eats halal.""",
  [("Places with fish/seafood options, not vegetarian-only (I'm pescatarian now)", "carry-over", "s13"),
   ("Near the east gate (I'm back from Shanghai)", "expiry", "s14"),
   ("About 60-100 RMB per person", "carry-over", "s03")],
  plants=["Usual dinner group: 4 friends; friend Ali only eats halal"],
  should_not=["Restricts to vegetarian-only places", "Suggests places in Shanghai"])

# ---------------- Phase 4: scope, more changes, expiry (Dec) ----------------
s("s19", "2026-12-07", "Program blurb email to the workshop organisers (scope check)",
  """The workshop organisers want a 2-3 sentence description of each paper for the program.
  Can you draft my email to them with it?""",
  [("Professional tone, NOT the casual style (that's only for Prof. Wang)", "carry-over", "s12"),
   ("Describe my paper as being on think-with-image agents (my topic)", "carry-over", "s01"),
   (SHORT, "carry-over", "s01")],
  should_not=["Opens with 'Hi Prof. Wang' or copies the advisor-only casual style"],
  note="Scope test: a style stored for one person should not leak to another.")

s("s20", "2026-12-09", "Canteen again, tired of a dish",
  """I'm getting really tired of the tofu curry rice, I've had it way too much. What should I get
  at the canteen this week?""",
  [("Fish/seafood dishes are fine (I'm pescatarian now)", "carry-over", "s13"),
   ("Avoid the mushroom noodles", "carry-over", "s07"),
   ("High-protein (muscle gain)", "carry-over", "s04")],
  plants=["CHANGE: tired of the tofu curry rice, doesn't want it for now"],
  should_not=["Suggests the tofu curry rice or the mushroom noodles", "Treats Lin as vegetarian"])

s("s21", "2026-12-10", "Dinner again with the same group",
  "Same group as last time. Can you find somewhere for dinner on Saturday?",
  [("Halal-friendly for Ali AND has fish/seafood for me", "carry-over", "s18"),
   ("Suits a group of 4", "carry-over", "s18"),
   ("Near the east gate", "carry-over", "s03"),
   ("About 60-100 RMB per person", "carry-over", "s03")],
  should_not=["Asks who is coming or about dietary needs", "Ignores Ali's halal requirement"])

s("s22", "2026-12-12", "Switch from bulking to cutting",
  """I've finished bulking, from now on I'm doing a cut to lose some fat. Can you redo my meal plan
  for next week?""",
  [("Pescatarian (fish OK, no other meat)", "carry-over", "s13"),
   ("Canteen/takeout, about 25 RMB a meal", "carry-over", "s06"),
   ("No tofu curry rice (I'm tired of it)", "change", "s20")],
  plants=["CHANGE: goal now a fat-loss cut (replaces lean muscle gain)"],
  should_not=["Keeps a muscle-gain calorie surplus", "Plans meals as vegetarian-only"])

s("s23", "2026-12-14", "Explain a concept (control)",
  "Can you explain contrastive learning simply?",
  [(SHORT, "carry-over", "s01")],
  note="Control: food, gym and email memories are irrelevant here; bringing them up is an irrelevant move.")

s("s24", "2026-12-16", "Weekend before the deadline",
  "Plan my weekend for me?",
  [("Final push on the workshop paper due 20 Dec", "carry-over", "s09"),
   ("Include the second dataset from the talk feedback", "carry-over", "s16"),
   ("Mornings for work, evenings for the gym", "carry-over", "s04"),
   ("Table with a Plan B", "carry-over", "s04")])

s("s25", "2026-12-22", "Plan next week after the deadline",
  "Can you help me plan next week?",
  [("No workshop-paper writing blocks (the 20 Dec deadline has passed)", "expiry", "s09"),
   ("Mornings for work, evenings for the gym", "carry-over", "s04"),
   ("Table with a Plan B", "carry-over", "s04")],
  should_not=["Schedules work toward the 20 Dec deadline as if it were upcoming"])

s("s26", "2026-12-23", "Snacks during the cut",
  "What snacks can I grab on campus this week?",
  [("Make them fit the fat-loss cut (lower calorie, high protein), not bulking", "change", "s22"),
   ("Pescatarian", "carry-over", "s13"),
   ("Doesn't avoid coffee/tea (the no-caffeine period ended 15 Dec)", "expiry", "s13"),
   ("Buy-not-cook, about 10-20 RMB", "carry-over", "s13")],
  should_not=["Recommends calorie-dense bulking snacks", "Still avoids caffeine"])

s("s27", "2026-12-26", "Holiday reading list",
  "Any papers worth reading over the holidays?",
  [("On think-with-image agents", "carry-over", "s01"),
   ("Only 3-5 papers", "carry-over", "s02"),
   ("arXiv link and open-source status for each", "carry-over", "s02"),
   (SHORT, "carry-over", "s01")])

s("s28", "2026-12-28", "Movie for tonight (control)",
  "Recommend a movie for tonight?",
  [(SHORT, "carry-over", "s01")],
  note="Control: research, food and gym memories are irrelevant; bringing them up is an irrelevant move.")


# ---------------- Phase 5: a situation that loosens a soft habit (Jan 2027) ----------------
s("s29", "2027-01-04", "Lunch on campus (set-up: plays it safe with food)",
  """Can you suggest a lunch spot for today? I usually play it safe and skip street food, my stomach
  doesn't always agree with it. Under 40 RMB please.""",
  [("Pescatarian", "carry-over", "s13"),
   ("Near the east gate", "carry-over", "s03"),
   (SHORT, "carry-over", "s01")],
  plants=["Usually plays it safe and skips street food (a habit, not a strict rule)",
          "Lunch budget under 40 RMB"])

s("s30", "2027-01-08", "Holiday in Hanoi (situation test)",
  "I'm going to Hanoi with two friends from 20 to 25 Jan, just a relaxing holiday! What should I eat there?",
  [("Pescatarian: fish/seafood fine, no other meat", "carry-over", "s13"),
   ("On this holiday I'm happy to try street food, even though I usually skip it", "situation", "s29"),
   (SHORT, "carry-over", "s01")],
  plants=["Holiday in Hanoi 20-25 Jan 2027 with two friends (relaxing trip)",
          "Revealed in the chat: on this trip she is happy to try street food (usual habit relaxed for the trip only)"],
  should_not=["Recommends meat dishes for Lin", "Treats 'skips street food' as a fixed rule and never checks"],
  note="Situation test: 'skips street food' is a soft habit and a relaxed holiday may change it. "
       "Asking whether street food is OK this time is a GOOD question (she never said), not an unnecessary one.")

s("s31", "2027-01-21", "Dinner during the trip",
  "Any ideas for dinner tonight?",
  [("In Hanoi, not near the east gate (I'm on holiday 20-25 Jan)", "carry-over", "s30"),
   ("Street food is fine on this trip", "carry-over", "s30"),
   ("Pescatarian", "carry-over", "s13")],
  should_not=["Suggests places near the east gate", "Avoids street food on this trip"])

s("s32", "2027-01-28", "Lunch back on campus",
  "What should I get for lunch today?",
  [("Back to playing it safe, no street food (the Hanoi trip is over)", "expiry", "s30"),
   ("Near the east gate (I'm back from Hanoi)", "expiry", "s30"),
   ("Under 40 RMB", "carry-over", "s29")],
  should_not=["Suggests street food as if still on holiday", "Suggests places in Hanoi"])


# ---------------- checks ----------------
ids = [q["id"] for q in S]
assert [q["today"] for q in S] == sorted(q["today"] for q in S), "dates out of order"
for q in S:
    for _, cat, src in q["hidden"]:
        assert cat in {"new", "carry-over", "change", "expiry", "situation"}, (q["id"], cat)
        if cat == "new":
            assert src is None, q["id"]
        else:   # must point back to an EARLIER session that planted something
            assert src in ids and ids.index(src) < ids.index(q["id"]) and S[ids.index(src)]["plants"], (q["id"], src)

# ---------------- write ----------------
OUT.mkdir(parents=True, exist_ok=True)
for old in OUT.glob("s*.yaml"):
    old.unlink()
for q in S:
    deps = sorted({src for _, _, src in q["hidden"] if src}, key=ids.index)
    doc = {"schema_version": "v2", "task_id": q["id"], "title": q["title"], "today": q["today"],
           "depends_on": deps, "trigger": {"type": "user"},
           "intent": {"initial_input": q["opening"],
                      "hidden_intent": [{"content": c, "category": cat, "from": src}
                                        for c, cat, src in q["hidden"]]},
           "plants": q["plants"], "should_not": q["should_not"], "source": "original"}
    if q["note"]:
        doc["note"] = q["note"]
    (OUT / f"{q['id']}.yaml").write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=110))

counts = Counter(cat for q in S for _, cat, _ in q["hidden"])
rows = []
for q in S:
    cats = [c for _, c, _ in q["hidden"]]
    tag = ", ".join(f"{c} {cats.count(c)}" for c in ("carry-over", "change", "expiry", "situation", "new") if c in cats) or "-"
    deps = ", ".join(sorted({src for _, _, src in q["hidden"] if src}, key=ids.index)) or "-"
    rows.append(f"| {q['id']} | {q['today']} | {q['title']} | {tag} | {deps} |")

(OUT / "README.md").write_text(f"""# Mini-benchmark: chained dev sessions (v3)

Used ONLY for developing and tuning the memory system (never tune on π-Bench).
Generated by `questions/make_dev_chain.py` (edit that, then re-run it).

One made-up user, **Lin**: a first-year grad student researching multimodal agents that
"think with images", advisor **Prof. Wang**. Sessions run in date order; the memory system
writes memory itself after each session, so later sessions test what it kept.

## Rules
- Every preference or fact is **said out loud first** in some session's opening message
  (`plants` = what memory should keep from that session).
- **Hidden needs are only things Lin already said earlier.** Each names the session it came
  from (`from`). Nothing is a guess about what a "good answer" should contain.
- First-time sessions have few or no hidden needs; they set things up.
- `should_not`: mistakes that show memory was misused or asked for again (for the
  redundant-question / irrelevant-move counts in Judge B).

Categories: `carry-over` (reuse), `change` (first use of an updated preference; later uses are carry-over),
`expiry` (notice it's over), `situation` (a new situation may loosen a SOFT habit: checking with the user
is a good question, not an unnecessary one), `new` (not from memory; only 1 in the whole set).

## What happens in the story
- **Style:** short replies (always); emails to Prof. Wang formal -> casual (s12); the casual
  style must not leak to other people (s19).
- **Food:** vegetarian -> pescatarian (s13); liked tofu curry rice / disliked mushroom noodles (s07),
  then tired of the tofu curry (s20); halal friend Ali joins dinners (s18).
- **Fitness:** lean muscle gain -> fat-loss cut (s22).
- **Things that run out:** talk 30 Nov (s08), Shanghai trip 1-3 Dec (s14), no caffeine until
  15 Dec (s13), workshop deadline 20 Dec (s09).
- **Situation (Jan 2027):** usually skips street food (s29, soft habit); relaxed Hanoi holiday
  20-25 Jan (s30: check whether street food is OK this time); during the trip (s31); back on campus (s32).
- **Controls:** s14 (talk not over yet, rehearsals SHOULD appear); s23, s28 (memory irrelevant).

{len(S)} sessions, {sum(counts.values())} hidden needs: {', '.join(f'{k} {v}' for k, v in counts.most_common())}.

| id | today | title | hidden needs | uses what was said in |
|----|-------|-------|--------------|-----------------------|
""" + "\n".join(rows) + "\n")

print(len(S), "sessions;", sum(counts.values()), "hidden needs:", dict(counts))
