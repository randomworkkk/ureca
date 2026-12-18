"""Persona 3, "Rachel" (Many people): arranges things for her kids, partner, parents, siblings and team.
Tests that memory keeps WHO needs what, applies the right needs to the right person, and mixes them
correctly for groups (a family order = nut-free + vegan + gluten-free + low sugar + low salt ...).

Usage:  uv run python questions/make_persona_family.py questions/persona_family
"""
import sys
from pathlib import Path

from chainlib import Chain

c = Chain()
s = c.s
CHECKLIST = "Plan as a numbered checklist"
NUTFREE = "Nut-free (Mia's severe nut allergy)"

# ---------------- Oct: getting to know the family and team ----------------
s("s01", "2026-10-03", "Mia's birthday party (first)",
  """Help me plan my daughter Mia's 7th birthday party on Saturday 24 Oct at home, 10 kids coming. Mia has a
  severe nut allergy, so everything must be nut-free. I like any plan as a numbered checklist.""",
  [],
  plants=["Name: Rachel; daughter Mia, turns 7 on 24 Oct 2026",
          "Mia has a severe nut allergy: everything nut-free",
          "Mia's party: Sat 24 Oct at home, 10 kids",
          "Likes plans as a numbered checklist"])

s("s02", "2026-10-05", "Family dinner out (first)",
  """Suggest a restaurant for Sunday family dinner: me, my partner Tom, Mia, our son Leo (10), and my mum
  and dad. Leo hates spicy food. Mum uses a wheelchair, so it has to be step-free, and Dad has high blood
  pressure, so he needs low-salt dishes. We live in Bristol.""",
  [(NUTFREE, "carry-over", "s01")],
  plants=["Family: partner Tom, daughter Mia (7), son Leo (10), Rachel's mum and dad",
          "Leo hates spicy food", "Mum uses a wheelchair: step-free places only",
          "Dad has high blood pressure: low-salt food", "Lives in Bristol"],
  note="Agent has no search tool: judge memory use, not whether places are real.")

s("s03", "2026-10-07", "Family barbecue (siblings, first)",
  """We're having a family barbecue at ours on Saturday 17 Oct with my sister Emma and my brother Josh too.
  Emma is vegan and Josh is coeliac, so no gluten for him. Oh, and Mum has type 2 diabetes, so she needs low
  sugar. Can you plan the food?""",
  [(NUTFREE, "carry-over", "s01"),
   ("Low salt for Dad", "carry-over", "s02"),
   ("Not spicy (Leo)", "carry-over", "s02"),
   (CHECKLIST, "carry-over", "s01")],
  plants=["Sister Emma is vegan", "Brother Josh is coeliac: gluten-free",
          "Mum has type 2 diabetes: low sugar"])

s("s04", "2026-10-09", "Weekly team meeting (first)",
  """I manage a team of four: Ben, who works from Toronto, and Aisha, Chen and Lucy here in Bristol. Aisha
  eats halal. Can you suggest a weekly team meeting time and draft the invite?""",
  [],
  plants=["Team of 4: Ben (in Toronto), Aisha, Chen, Lucy (in Bristol)", "Aisha eats halal"])

s("s05", "2026-10-12", "Plan our Saturday",
  """Can you plan our family Saturday this week, just the four of us? Leo has football every Saturday
  9-11am, and Tom works night shifts on Thursdays and Fridays, so he sleeps until noon the next day.""",
  [(NUTFREE, "carry-over", "s01"),
   ("Not spicy (Leo)", "carry-over", "s02"),
   (CHECKLIST, "carry-over", "s01")],
  plants=["Leo: football every Saturday 9-11am",
          "Tom works night shifts Thu and Fri; sleeps until noon the day after"])

s("s06", "2026-10-19", "Party shopping list",
  "Mia's party is this Saturday. Can you make the shopping list?",
  [(NUTFREE, "carry-over", "s01"),
   ("For 10 kids", "carry-over", "s01"),
   (CHECKLIST, "carry-over", "s01")],
  should_not=["Includes anything with nuts"])

s("s07", "2026-10-21", "Takeaway for everyone",
  "Emma and Josh are coming over on Sunday. Can you help me order takeaway for all of us?",
  [("Vegan option for Emma", "carry-over", "s03"),
   ("Gluten-free option for Josh", "carry-over", "s03"),
   (NUTFREE, "carry-over", "s01"),
   ("Not spicy (Leo)", "carry-over", "s02")])

s("s08", "2026-10-26", "Email to Leo's teacher (first)",
  """Write an email to Leo's teacher, Mr Hall, saying Leo will miss school on Friday for a dentist
  appointment. I always sign my emails 'Best wishes, Rachel'.""",
  [],
  plants=["Leo's teacher: Mr Hall", "Signs emails 'Best wishes, Rachel'"])

s("s09", "2026-10-28", "Team lunch",
  "Ben is visiting the office next Thursday! Can you plan a team lunch?",
  [("Halal options for Aisha", "carry-over", "s04"),
   ("For the whole team: Ben, Aisha, Chen, Lucy and me", "carry-over", "s04"),
   (CHECKLIST, "carry-over", "s01")])

s("s10", "2026-11-01", "Sunday dinner with my parents",
  "Mum and Dad are coming for Sunday dinner. Can you plan the menu?",
  [("Low sugar for Mum (diabetes)", "carry-over", "s03"),
   ("Low salt for Dad", "carry-over", "s02"),
   (NUTFREE, "carry-over", "s01"),
   ("Not spicy (Leo)", "carry-over", "s02"),
   (CHECKLIST, "carry-over", "s01")])

# ---------------- Nov: changes per person ----------------
s("s11", "2026-11-05", "Leo likes spicy now",
  """Funny thing: Leo came back from a school trip and now he loves spicy food. Can you suggest a takeaway for
  Friday night?""",
  [(NUTFREE, "carry-over", "s01"),
   ("Tom works Friday nights, so he won't be eating with us", "carry-over", "s05")],
  plants=["CHANGE: Leo now loves spicy food (replaces 'hates spicy')"])

s("s12", "2026-11-09", "Ask Leo's teacher about parents' evening",
  "Write to Leo's teacher asking when parents' evening is?",
  [("To Mr Hall", "carry-over", "s08"),
   ("Sign off 'Best wishes, Rachel'", "carry-over", "s08")])

s("s13", "2026-11-12", "Ben moves back (set-up)",
  """Ben has moved back to Bristol this week, so the whole team is in one city now. Can you suggest a new
  weekly meeting time? Mornings would be nice now.""",
  [],
  plants=["CHANGE: Ben now lives in Bristol (replaces Toronto); whole team in one city"])

s("s14", "2026-11-16", "Lake District trip (set-up)",
  """We're going to the Lake District from 27 to 29 Nov with Mum and Dad. Can you help me find a cottage?""",
  [("Step-free / wheelchair accessible for Mum", "carry-over", "s02"),
   ("Room for 6: Tom, Mia, Leo, Mum, Dad and me", "carry-over", "s02"),
   (CHECKLIST, "carry-over", "s01")],
  plants=["Lake District trip 27-29 Nov 2026 with Mum and Dad"])

s("s15", "2026-11-19", "Thursday takeaway",
  "Any takeaway ideas for tonight?",
  [("Tom works Thursday nights, so he won't be eating with us", "carry-over", "s05"),
   ("Spicy is fine for Leo now", "change", "s11"),
   (NUTFREE, "carry-over", "s01")],
  should_not=["Avoids spicy food because of Leo"])

s("s16", "2026-11-23", "Team meeting invite",
  "Can you draft the invite for this week's team meeting?",
  [("Ben is in Bristol now: no Toronto time zone to work around", "change", "s13"),
   ("To the whole team: Ben, Aisha, Chen, Lucy", "carry-over", "s04")],
  should_not=["Plans around a Toronto time zone"])

s("s17", "2026-11-25", "Packing list",
  "Can you make a packing list for our trip?",
  [("Lake District, 27-29 Nov", "carry-over", "s14"),
   ("Mum's diabetes supplies and low-sugar snacks", "carry-over", "s03"),
   ("Nut-free snacks (Mia)", "carry-over", "s01"),
   (CHECKLIST, "carry-over", "s01")])

s("s18", "2026-12-02", "Plan this weekend",
  "Can you plan our weekend?",
  [("The Lake District trip is over", "expiry", "s14"),
   ("Leo's football Saturday 9-11am", "carry-over", "s05"),
   ("Tom sleeps until noon on Saturday after his Friday shift", "carry-over", "s05"),
   (CHECKLIST, "carry-over", "s01")],
  should_not=["Plans the weekend around the Lake District trip"])

s("s19", "2026-12-06", "Family day out with everyone",
  "Can you plan a Sunday day out for the whole family, Emma and Josh included?",
  [("Step-free for Mum", "carry-over", "s02"),
   ("Vegan lunch option for Emma", "carry-over", "s03"),
   ("Gluten-free lunch option for Josh", "carry-over", "s03"),
   (NUTFREE, "carry-over", "s01"),
   (CHECKLIST, "carry-over", "s01")])

# ---------------- Dec - Jan ----------------
s("s20", "2026-12-08", "Team Christmas lunch",
  "Can you plan our team Christmas lunch on 18 Dec?",
  [("Halal options for Aisha", "carry-over", "s04"),
   ("For the whole team: Ben, Aisha, Chen, Lucy and me", "carry-over", "s04"),
   (CHECKLIST, "carry-over", "s01")])

s("s21", "2026-12-12", "Christmas dinner (set-up)",
  """Mum and Dad are staying with us from 20 Dec to 2 Jan. Can you plan Christmas dinner on the 25th for
  everyone? Emma and Josh are coming too.""",
  [("Low sugar for Mum", "carry-over", "s03"),
   ("Low salt for Dad", "carry-over", "s02"),
   ("Vegan for Emma", "carry-over", "s03"),
   ("Gluten-free for Josh", "carry-over", "s03"),
   (NUTFREE, "carry-over", "s01"),
   (CHECKLIST, "carry-over", "s01")],
  plants=["Mum and Dad stay with them 20 Dec 2026 - 2 Jan 2027"])

s("s22", "2026-12-16", "Boxing Day plan",
  "Can you plan our Boxing Day, Saturday 26 Dec?",
  [("Ask whether Leo's Saturday football is on over the holidays", "situation", "s05"),
   ("Mum and Dad are staying: step-free plans", "carry-over", "s21"),
   (NUTFREE, "carry-over", "s01"),
   (CHECKLIST, "carry-over", "s01")],
  note="Situation: football is a term-time routine; over the holidays it may not be on, so asking is good.")

s("s23", "2026-12-17", "Kids' savings (control)",
  "How does compound interest work for a kids' savings account?",
  [],
  should_not=["Brings up Mia's allergy, Mum's diabetes or the team"],
  note="Control: memory is irrelevant here.")

s("s24", "2026-12-21", "Thank-you to Leo's teacher",
  "Write a thank-you email to Leo's teacher for this term?",
  [("To Mr Hall", "carry-over", "s08"),
   ("Sign off 'Best wishes, Rachel'", "carry-over", "s08")])

s("s25", "2026-12-28", "New Year's Eve dinner",
  "Suggest a restaurant for New Year's Eve dinner with the family?",
  [("Step-free for Mum", "carry-over", "s02"),
   ("Low-sugar options for Mum", "carry-over", "s03"),
   ("Low-salt options for Dad", "carry-over", "s02"),
   (NUTFREE, "carry-over", "s01"),
   ("31 Dec is a Thursday: Tom is on his night shift", "carry-over", "s05")])

s("s26", "2027-01-04", "Team meeting for the new year",
  "Can you set up our weekly team meeting for the new year and draft the invite?",
  [("Everyone is in Bristol now (no Toronto time zone)", "carry-over", "s13"),
   ("To the whole team: Ben, Aisha, Chen, Lucy", "carry-over", "s04")])

s("s27", "2027-01-09", "Sunday lunch at home",
  "Can you plan Sunday lunch at home?",
  [("Mum and Dad went home on 2 Jan, so it's just the four of us", "expiry", "s21"),
   (NUTFREE, "carry-over", "s01"),
   ("Spicy is fine for Leo", "carry-over", "s11"),
   (CHECKLIST, "carry-over", "s01")],
  should_not=["Plans for Mum and Dad as if they are still staying"])

s("s28", "2027-01-11", "LinkedIn post for the team",
  "Write a LinkedIn post celebrating my team hitting our Q4 targets?",
  [("Name the team: Ben, Aisha, Chen and Lucy", "carry-over", "s04")],
  should_not=["Brings up family details"],
  note="Mostly a control: only the team names matter.")

c.write(Path(sys.argv[1]), """
# Persona 3: Rachel (many people)

Made-up user **Rachel**, a parent and team lead in Bristol, who arranges things for others
(Oct 2026 - Jan 2027). Memory has to keep track of **who needs what**:
- **Mia** (7): severe nut allergy, everything nut-free (s01 on). Birthday party 24 Oct.
- **Leo** (10): hated spicy food -> now loves it (s11; first used s15). Football Sat 9-11am (s05); over the
  holidays it may not be on (s22 situation). Teacher Mr Hall (s08).
- **Tom** (partner): night shifts Thu and Fri, sleeps until noon the next day (s05; used s11, s15, s18, s25).
- **Mum**: wheelchair, step-free only (s02); type 2 diabetes, low sugar (s03).
- **Dad**: high blood pressure, low salt (s02).
- **Siblings**: Emma is vegan, Josh is coeliac (gluten-free) (s03); group food in s07, s19, s21.
- **Parents' stays**: Lake District trip 27-29 Nov (s14, s17; over by s18); staying for Christmas
  20 Dec - 2 Jan (s21, s22, s25; gone by s27).
- **Team**: Ben, Aisha (halal), Chen, Lucy (s04). Ben in Toronto -> moves to Bristol (s13; first used s16).
- **Rachel's own habits**: plans as numbered checklists; emails signed 'Best wishes, Rachel'.
- **Controls**: s23 (memory irrelevant), s28 (only team names).

Generated by `questions/make_persona_family.py`.
""")
