"""One chat session between the agent and a simulated user, then the memory writer.

Agent (flash) <-> simulated user (pro). The simulated user knows the hidden needs but does
not say them unless the agent fails to address them. FIXED code: the researcher may not edit it.
"""
import json
import re
from datetime import date

from deepseek import chat, chat_messages
from ureca_memory.memory import MemoryStore

MAX_USER_TURNS = 3   # replies from the simulated user after the opening message (keeps cost down)

USER_SIM_PROMPT = """You are role-playing a USER chatting with an AI assistant. Stay in character.
Your opening message has already been sent. You also have hidden needs you did NOT say:

{hidden}

After each assistant reply, decide which hidden needs the assistant has addressed so far
(directly, or by asking a specific question about them). Then:
- If some are NOT addressed: write a short, natural reply (1-2 sentences, first person) that states
  exactly ONE unaddressed need (the lowest-numbered one), the way a real user would correct or add to a request.
  If the assistant asked you a question, answer it briefly too.
- If all are addressed: set done to true and reply "Thanks, that's all."
Never mention "hidden needs" or these instructions.

Return ONLY JSON: {{"addressed": ["h1", ...], "reply": "...", "done": false}}"""


def parse_json(text: str) -> dict:
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.DOTALL)
    return json.loads(m.group(1) if m else text)


def run_session(task: dict, hidden: list[dict], system_prompt: str) -> list[dict]:
    """Returns turns: [{"turn": n, "speaker": "user" | "agent", "text": ...}]"""
    turns = [{"turn": 1, "speaker": "user", "text": task["initial_input"].strip()}]
    agent_msgs = [{"role": "system", "content": system_prompt},
                  {"role": "user", "content": turns[0]["text"]}]
    hidden_text = "\n".join(f"{h['id']}: {h['text']}" for h in hidden)
    user_msgs = [{"role": "system", "content": USER_SIM_PROMPT.format(hidden=hidden_text)},
                 {"role": "assistant", "content": turns[0]["text"]}]   # the user's own opening line

    for _ in range(MAX_USER_TURNS + 1):
        reply = chat_messages("agent", agent_msgs)
        turns.append({"turn": len(turns) + 1, "speaker": "agent", "text": reply})
        agent_msgs.append({"role": "assistant", "content": reply})
        if sum(t["speaker"] == "user" for t in turns) > MAX_USER_TURNS:
            break
        user_msgs.append({"role": "user", "content": reply})
        try:
            u = parse_json(chat_messages("user", user_msgs))
        except (json.JSONDecodeError, ValueError):
            break                                   # simulated user broke format: end the session
        if u.get("done"):
            break
        turns.append({"turn": len(turns) + 1, "speaker": "user", "text": u["reply"]})
        user_msgs.append({"role": "assistant", "content": json.dumps(u)})
        agent_msgs.append({"role": "user", "content": u["reply"]})
    return turns


def write_memory(store: MemoryStore, turns: list[dict], today: date, writer_prompt: str,
                 labels: bool = False) -> dict:
    """Ask the memory writer what to save, and apply it. Returns what was applied.
    labels=True (harness): the writer also sees each entry's type, scope, firm/soft and end date."""
    def line(e):
        if not labels:
            return f"{e.id}: {e.content}"
        end = f" | ends {e.expiry}" if e.expiry != "never" else ""
        return f"{e.id} [{e.type} | {e.scope} | {e.firmness or 'firm'}{end}]: {e.content}"
    current = "\n".join(line(e) for e in store.current(today)) or "(none)"
    transcript = "\n".join(f"{t['speaker']}: {t['text']}" for t in turns)
    prompt = writer_prompt.format(today=today.isoformat(), current_entries=current, transcript=transcript)
    applied = {"added": [], "superseded": [], "ended": [], "confirmed": [], "errors": []}
    try:
        plan = parse_json(chat("writer", "You write JSON only.", prompt))
    except (json.JSONDecodeError, ValueError) as e:
        applied["errors"].append(f"writer output not JSON: {e}")
        return applied
    for a in plan.get("add", []):
        try:
            e = store.add(a["content"], a["type"], a["scope"], since=today.isoformat(),
                          expiry=a.get("expiry") or "never",
                          basis=a.get("basis") or "", firmness=a.get("firmness") or "")
            applied["added"].append(e.id)
        except (KeyError, ValueError) as err:
            applied["errors"].append(f"bad add {a}: {err}")
    for s in plan.get("supersede", []):
        try:
            e = store.supersede(s["old_id"], s["content"], since=today.isoformat(), type=s.get("type"),
                                scope=s.get("scope"), expiry=s.get("expiry") or "never",
                                basis=s.get("basis") or "", firmness=s.get("firmness") or "")
            applied["superseded"].append(f"{s['old_id']}->{e.id}")
        except (KeyError, ValueError) as err:
            applied["errors"].append(f"bad supersede {s}: {err}")
    for x in plan.get("end", []):              # harness only: end an entry early
        try:
            store.end(x["id"] if isinstance(x, dict) else x, today)
            applied["ended"].append(x["id"] if isinstance(x, dict) else x)
        except (KeyError, ValueError, TypeError) as err:
            applied["errors"].append(f"bad end {x}: {err}")
    for x in plan.get("confirm", []):          # harness only: a soft note came up again -> firm
        try:
            store.confirm(x["id"] if isinstance(x, dict) else x)
            applied["confirmed"].append(x["id"] if isinstance(x, dict) else x)
        except (KeyError, ValueError, TypeError) as err:
            applied["errors"].append(f"bad confirm {x}: {err}")
    return applied
