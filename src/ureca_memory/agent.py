"""Minimal agent loop. The model here is a PRETEND one (free, no API calls)."""
from datetime import date


# --- Tools: plain Python functions the model is allowed to ask for ---
def get_today() -> str:
    return date.today().isoformat()


TOOLS = {"get_today": get_today}


# --- Pretend model: gives fixed replies so we can test the loop for free ---
def pretend_model(messages: list[dict]) -> dict:
    if messages[-1]["role"] == "user":            # first turn: ask for a tool
        return {"role": "assistant", "tool_call": "get_today"}
    tool_result = messages[-1]["content"]          # after the tool ran: answer
    return {"role": "assistant", "content": f"Today is {tool_result}."}


# --- The loop ---
def run_agent(user_message: str, memory_text: str = "", model=pretend_model,
              max_steps: int = 5) -> str:
    messages = []
    if memory_text:                                # memory goes in first, as "system" info
        messages.append({"role": "system", "content": memory_text})
    messages.append({"role": "user", "content": user_message})
    for step in range(max_steps):
        reply = model(messages)                    # 1. ask the model
        messages.append(reply)
        print(f"step {step}: {reply}")
        if "tool_call" not in reply:               # 2. no tool asked -> done
            return reply["content"]
        result = TOOLS[reply["tool_call"]]()       # 3. run the tool
        messages.append({"role": "tool", "content": result})  # 4. send result back
    return "Stopped: too many steps."
