from datetime import date

from ureca_memory.agent import run_agent
from ureca_memory.memory import MemoryStore, memory_prompt


def main() -> None:
    # A small demo memory covering the three cases: carry-over, change, expiry.
    store = MemoryStore()   # in memory only; nothing saved to disk
    store.add("Prefers papers from 2024 onwards only", "preference",
              "paper recommendations", since="2026-11-10")
    old = store.add("Wants emails to Prof. Wang to be formal, starting with 'Dear Prof. Wang'",
                    "preference", "emails to advisor", since="2026-11-05")
    store.supersede(old.id, "Wants emails to Prof. Wang short and casual: 'Hi', bullet points, "
                    "sign off with first name. Changed because Prof. Wang said formal is unnecessary",
                    since="2026-11-20")
    store.add("Preparing a lab group-meeting talk, on 30 Nov 2026", "goal",
              "talk prep", since="2026-11-01", expiry="2026-11-30")

    today = date(2026, 12, 3)
    store.expire_old(today)   # the presentation's date has passed -> expired
    print("=== ALL ENTRIES (kept forever) ===")
    for e in store.entries:
        print(e)
    print("\n=== STRUCTURED (what the agent sees) ===")
    print(memory_prompt(store, today, structured=True))
    print("\n=== PLAIN BASELINE (same sentences, no labels) ===")
    print(memory_prompt(store, today, structured=False))

    print("\n=== AGENT RUN ===")
    answer = run_agent("What is today's date?", memory_text=memory_prompt(store, today))
    print("FINAL ANSWER:", answer)
