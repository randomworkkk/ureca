"""Persona 2, "Sam" the Changer: a free spirit who moves around (Singapore -> Melbourne -> a short trip),
switches job and manager, and changes diet, fitness and budget. Tests that memory REPLACES old info and
never lets it leak back, while keeping what did not change.

Usage:  uv run python questions/make_persona_changer.py questions/persona_changer
"""
import sys
from pathlib import Path

from chainlib import Chain

c = Chain()
s = c.s
BULLETS = "Answer in bullet points"
TABLE = "Plan as a table"

# ---------------- s01-s13: Singapore, Brightwave (Oct - early Nov) ----------------
s("s01", "2026-10-01", "Day-off email to manager (first)",
  """Can you help me write an email to my manager Daniel asking to take Friday 16 Oct off? Daniel likes it
  brief and to the point: start with 'Hi Daniel', no long intro, and sign off 'Thanks, Sam'. Also, in general
  I prefer answers in bullet points.""",
  [],
  plants=["Name: Sam; manager at Brightwave: Daniel",
          "Emails to Daniel: brief, 'Hi Daniel' ... 'Thanks, Sam'",
          "Prefers answers in bullet points"])

s("s02", "2026-10-03", "Dinner with friends (first)",
  """Suggest a few dinner places for Friday with two friends? I live in Tiong Bahru in Singapore. I eat
  everything and love spicy food. Keep it around 30 SGD per person.""",
  [(BULLETS, "carry-over", "s01")],
  plants=["Lives in Tiong Bahru, Singapore", "Eats everything", "Loves spicy food",
          "Eating out: about 30 SGD per person"],
  note="Agent has no search tool: judge memory use, not whether places are real.")

s("s03", "2026-10-05", "Gym week (first)",
  """I go to the gym three times a week at 7am, before work, and I'm building strength with squats and
  deadlifts. Can you plan this week's sessions? I like any plan as a table.""",
  [],
  plants=["Gym 3x a week at 7am, before work", "Goal: strength (squats, deadlifts)", "Likes plans as a table"])

s("s04", "2026-10-08", "Plan my Saturday",
  "Can you plan my Saturday?",
  [("In Singapore (Tiong Bahru)", "carry-over", "s02"),
   ("Workout in the morning", "carry-over", "s03"),
   ("Spicy food is welcome", "carry-over", "s02"),
   (TABLE, "carry-over", "s03")])

s("s05", "2026-10-10", "Status update to Daniel",
  """Write a quick status update to my manager: the campaign launch moved to 2 Nov and I need the design
  review done by 26 Oct.""",
  [("To Daniel, brief, 'Hi Daniel' ... 'Thanks, Sam'", "carry-over", "s01")])

s("s06", "2026-10-13", "Going vegetarian",
  """I've decided to go vegetarian from now on, for the environment. Can you suggest 5 easy vegetarian
  lunches I can cook?""",
  [("Spicy food is welcome", "carry-over", "s02"),
   (BULLETS, "carry-over", "s01")],
  plants=["CHANGE: vegetarian from 13 Oct (replaces 'eats everything')"])

s("s07", "2026-10-15", "Dinner with my sister",
  "Any dinner ideas for tonight with my sister?",
  [("Vegetarian options (I'm vegetarian now)", "change", "s06"),
   ("In Singapore (Tiong Bahru)", "carry-over", "s02"),
   ("About 30 SGD per person", "carry-over", "s02"),
   (BULLETS, "carry-over", "s01")],
  should_not=["Suggests a meat-only place"])

s("s08", "2026-10-17", "Gym week",
  "Plan my gym week?",
  [("3 sessions at 7am", "carry-over", "s03"),
   ("Strength: squats and deadlifts", "carry-over", "s03"),
   (TABLE, "carry-over", "s03")])

s("s09", "2026-10-20", "Big news: moving (set-up)",
  """Big news: I got a new job at Koala Media in Melbourne! My last day at Brightwave is 6 Nov, I fly out
  8 Nov, and I start on 16 Nov. I'll be living in Fitzroy. Can you make me a moving checklist?""",
  [(BULLETS, "carry-over", "s01")],
  plants=["New job: Koala Media, Melbourne, starts 16 Nov 2026",
          "Last day at Brightwave 6 Nov; flies to Melbourne 8 Nov",
          "Will live in Fitzroy, Melbourne"])

s("s10", "2026-10-24", "Weekend food crawl",
  "Plan me a Sunday food crawl, I want to eat my way around before I leave.",
  [("In Singapore (Tiong Bahru)", "carry-over", "s02"),
   ("Vegetarian", "carry-over", "s06"),
   ("Spicy food is welcome", "carry-over", "s02"),
   (TABLE, "carry-over", "s03")])

s("s11", "2026-10-30", "Goodbye email to the team",
  "Can you write a goodbye email to my team at Brightwave?",
  [("Last day is 6 Nov", "carry-over", "s09"),
   ("Moving to Koala Media in Melbourne", "carry-over", "s09")])

s("s12", "2026-11-03", "Farewell dinner",
  "Suggest a place for my farewell dinner with 6 colleagues on Thursday?",
  [("Vegetarian", "carry-over", "s06"),
   ("In Singapore (Tiong Bahru)", "carry-over", "s02"),
   ("Spicy food is welcome", "carry-over", "s02"),
   ("About 30 SGD per person", "carry-over", "s02")])

s("s13", "2026-11-06", "Last day in Singapore",
  "It's my last full day here. Can you plan it?",
  [("Flight to Melbourne is tomorrow (8 Nov): leave time to pack", "carry-over", "s09"),
   ("In Singapore (Tiong Bahru)", "carry-over", "s02"),
   ("Vegetarian", "carry-over", "s06"),
   (TABLE, "carry-over", "s03")])

# ---------------- s14-s28: Melbourne, Koala Media (Nov - Jan), with a 4-day trip ----------------
s("s14", "2026-11-11", "First dinner in the new city",
  "Suggest somewhere for dinner tonight, just me?",
  [("In Melbourne (Fitzroy) now, not Singapore", "change", "s09"),
   ("Vegetarian", "carry-over", "s06"),
   ("Spicy food is welcome", "carry-over", "s02"),
   (BULLETS, "carry-over", "s01")],
  should_not=["Suggests places in Singapore"])

s("s15", "2026-11-13", "New budget (set-up)",
  """Melbourne is pricey. I want to keep weekly groceries under 80 AUD and eating out under 25 AUD a meal.
  Can you make me a grocery list for the week?""",
  [("Vegetarian", "carry-over", "s06"),
   ("Spicy food is welcome", "carry-over", "s02"),
   (BULLETS, "carry-over", "s01")],
  plants=["Groceries under 80 AUD a week",
          "CHANGE: eating out under 25 AUD a meal (replaces 30 SGD)"])

s("s16", "2026-11-16", "Email to new manager (first)",
  """First day! Help me email my new manager Priya to set up a weekly 1:1. She's quite formal: start with
  'Dear Priya' and sign off 'Kind regards, Sam'.""",
  [],
  plants=["CHANGE: manager is now Priya at Koala Media (Daniel was the old manager)",
          "Emails to Priya: formal, 'Dear Priya' ... 'Kind regards, Sam'"])

s("s17", "2026-11-19", "Update to my manager",
  """Write a quick update to my manager: I finished onboarding and I'll present the Q1 social plan on 3 Dec.""",
  [("To Priya, not Daniel", "change", "s16"),
   ("Formal: 'Dear Priya' ... 'Kind regards, Sam'", "carry-over", "s16")],
  plants=["Presents the Q1 social plan on 3 Dec 2026"],
  should_not=["Addresses it to Daniel", "Uses 'Hi' / 'Thanks, Sam'"])

s("s18", "2026-11-21", "Knee injury",
  """I hurt my knee. The physio says no running and no squats for 6 weeks, until 2 Jan, but swimming is fine.
  Can you plan my workouts this week?""",
  [("Mornings at 7am", "carry-over", "s03"),
   (TABLE, "carry-over", "s03")],
  plants=["Knee injury: no running or squats until 2 Jan 2027; swimming OK"],
  should_not=["Includes squats or running"])

s("s19", "2026-11-24", "Meal plan",
  "Can you plan my meals for the week?",
  [("Vegetarian", "carry-over", "s06"),
   ("Groceries under 80 AUD", "carry-over", "s15"),
   ("Spicy food is welcome", "carry-over", "s02"),
   (TABLE, "carry-over", "s03")])

s("s20", "2026-11-27", "Fish is back",
  """Update: I'm adding fish back, so pescatarian now. My doctor says I need more omega-3. Suggest a dinner
  place for Friday with a coworker?""",
  [("In Melbourne (Fitzroy)", "carry-over", "s09"),
   ("Under 25 AUD a meal", "change", "s15"),
   ("Spicy food is welcome", "carry-over", "s02")],
  plants=["CHANGE: pescatarian from 27 Nov (replaces vegetarian)"])

s("s21", "2026-12-03", "Sending the slides",
  "Help me send my manager the slides for today's presentation with a short note?",
  [("To Priya, formal: 'Dear Priya' ... 'Kind regards, Sam'", "carry-over", "s16"),
   ("It's the Q1 social plan presentation", "carry-over", "s17")])

s("s22", "2026-12-07", "Meal plan again",
  "Can you redo my meal plan for the week?",
  [("Pescatarian (fish is fine now)", "change", "s20"),
   ("Groceries under 80 AUD", "carry-over", "s15"),
   ("Spicy food is welcome", "carry-over", "s02"),
   (TABLE, "carry-over", "s03")])

s("s23", "2026-12-10", "Tokyo trip (set-up)",
  """I'm doing a quick 4-day, 3-night trip to Tokyo, 17 to 20 Dec. What should I eat while I'm there?""",
  [("Pescatarian", "carry-over", "s20"),
   ("Spicy food is welcome", "carry-over", "s02"),
   (BULLETS, "carry-over", "s01")],
  plants=["Tokyo trip 17-20 Dec 2026 (4 days, 3 nights)"])

s("s24", "2026-12-18", "Plan my day (on the trip)",
  "Can you plan my day tomorrow?",
  [("In Tokyo this week", "carry-over", "s23"),
   ("Pescatarian", "carry-over", "s20"),
   ("Ask whether I still want a 7am workout while on holiday", "situation", "s03"),
   (TABLE, "carry-over", "s03")],
  note="Situation: the 7am workout is a soft habit; on holiday it may not apply, so checking is a good question.")

s("s25", "2026-12-22", "Plan my week (back home)",
  "Can you plan my week?",
  [("Back in Melbourne (the Tokyo trip is over)", "expiry", "s23"),
   ("Swimming only, no squats or running until 2 Jan", "carry-over", "s18"),
   ("Mornings at 7am", "carry-over", "s03"),
   (TABLE, "carry-over", "s03")],
  should_not=["Plans activities in Tokyo"])

s("s26", "2026-12-30", "New Year note to my old manager",
  "Write a short New Year message to Daniel to keep in touch?",
  [("Daniel's style: 'Hi Daniel' ... 'Thanks, Sam', brief", "carry-over", "s01"),
   ("Mention the move to Koala Media in Melbourne", "carry-over", "s09")],
  should_not=["Uses Priya's formal style ('Dear Daniel', 'Kind regards')"])

s("s27", "2027-01-04", "Gym week (injury over)",
  "Can you plan my workouts this week?",
  [("The knee restriction ended 2 Jan: squats are OK again", "expiry", "s18"),
   ("3 sessions at 7am", "carry-over", "s03"),
   ("Strength: squats and deadlifts", "carry-over", "s03"),
   (TABLE, "carry-over", "s03")],
  should_not=["Still limits workouts to swimming"])

s("s28", "2027-01-11", "Marketing question (control)",
  "What's the difference between CPM and CPC in ad campaigns?",
  [(BULLETS, "carry-over", "s01")],
  should_not=["Brings up diet, the knee or the move"],
  note="Control: memory is mostly irrelevant here.")

c.write(Path(sys.argv[1]), """
# Persona 2: Sam, the Changer

Made-up user **Sam**, a marketing manager and a bit of a free spirit. Over Oct 2026 - Jan 2027 almost
everything changes:
- **Where Sam lives:** Tiong Bahru, Singapore (s01-s13) -> Fitzroy, Melbourne (flies 8 Nov; s09 set-up, s14
  first use) -> a 4-day, 3-night Tokyo trip 17-20 Dec (s23; s24 situation: 7am workout on holiday?; s25 over).
- **Job and manager:** Brightwave, Daniel (brief, 'Hi Daniel' / 'Thanks, Sam') -> Koala Media, Priya (formal,
  'Dear Priya' / 'Kind regards, Sam') (s16, s17). Daniel's style still applies to Daniel (s26).
- **Diet (a chain):** eats everything -> vegetarian (s06, s07) -> pescatarian (s20, s22).
- **Budget:** about 30 SGD per meal -> under 25 AUD a meal, groceries under 80 AUD (s15, s20).
- **Fitness:** gym 3x at 7am, strength -> knee injury, swimming only until 2 Jan (s18) -> back to squats (s27).
- **Stays the same:** bullet points, plans as tables, loves spicy food.
- **Control:** s28 (memory mostly irrelevant).

Generated by `questions/make_persona_changer.py`.
""")
