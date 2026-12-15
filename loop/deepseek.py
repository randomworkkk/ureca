"""One thin wrapper for every DeepSeek call in the loop (agent, user, judge, writer, researcher).

Each call is independent: DeepSeek only sees the messages passed here.
Needs: the `openai` package, and DEEPSEEK_API_KEY in the environment
(run with:  uv run --env-file .env python loop/...).
"""
import os
from collections import defaultdict

BASE_URL = "https://api.deepseek.com"

# Model per role. The judge model must never change mid-project.
MODELS = {
    "agent": "deepseek-v4-flash",
    "writer": "deepseek-v4-flash",   # memory writer is part of the system being tested
    "user": "deepseek-v4-pro",       # simulated user
    "judge": "deepseek-v4-pro",
    "researcher": "deepseek-v4-pro",
}

# Token counts per role, so each run can report what it used.
USAGE: dict[str, dict[str, int]] = defaultdict(lambda: {"calls": 0, "input": 0, "output": 0})

# For offline tests: set to a function (role, messages) -> str and no API call is made.
FAKE = None

_client = None

# Optional: run the AGENT role on Claude instead (side test: is a miss the model's fault?).
# Set from run_mini.py --agent-model claude. Everything else stays on DeepSeek.
CLAUDE_AGENT_MODEL = None          # e.g. "claude-opus-5-5"
_claude = None


def _claude_chat(role: str, messages: list[dict]) -> str:
    """Agent call on Claude via the official anthropic SDK. Needs ANTHROPIC_API_KEY in .env."""
    global _claude
    if _claude is None:
        import anthropic
        _claude = anthropic.Anthropic()
    system = "\n\n".join(m["content"] for m in messages if m["role"] == "system")
    convo = [m for m in messages if m["role"] != "system"]
    resp = _claude.beta.messages.create(
        model=CLAUDE_AGENT_MODEL,
        max_tokens=16000,
        system=system,
        messages=convo,
        output_config={"effort": "medium"},
        cache_control={"type": "ephemeral"},          # history prefix repeats within a chat
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",                          # rerun on another model if declined
    )
    u = USAGE[role]
    u["calls"] += 1
    us = resp.usage
    u["input"] += us.input_tokens + (us.cache_read_input_tokens or 0) + (us.cache_creation_input_tokens or 0)
    u["output"] += us.output_tokens
    if resp.stop_reason == "refusal":
        raise RuntimeError(f"Claude declined: {resp.stop_details}")
    return "".join(b.text for b in resp.content if b.type == "text")


def chat_messages(role: str, messages: list[dict], temperature: float = 0.0) -> str:
    """Send a whole conversation (list of {role, content}) and return the reply text."""
    if FAKE is not None:
        USAGE[role]["calls"] += 1
        return FAKE(role, messages)
    if role == "agent" and CLAUDE_AGENT_MODEL:
        return _claude_chat(role, messages)
    global _client
    if _client is None:
        from openai import OpenAI
        _client = OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"], base_url=BASE_URL)
    resp = _client.chat.completions.create(
        model=MODELS[role], temperature=temperature, messages=messages,
    )
    u = USAGE[role]
    u["calls"] += 1
    if resp.usage:
        u["input"] += resp.usage.prompt_tokens
        u["output"] += resp.usage.completion_tokens
    return resp.choices[0].message.content


def chat_tool(role: str, messages: list[dict], tools: list[dict], temperature: float = 0.0,
              max_tokens: int | None = None) -> dict | None:
    """Ask the model to call one of `tools`; return the first call's arguments (dict), or None
    if it didn't call a tool. Used by the π-Bench (nanobot) memory baseline.
    With FAKE set, FAKE(role, messages) must return the arguments as a JSON string."""
    import json
    if FAKE is not None:
        USAGE[role]["calls"] += 1
        return json.loads(FAKE(role, messages))
    global _client
    if _client is None:
        from openai import OpenAI
        _client = OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"], base_url=BASE_URL)
    kwargs = {"max_tokens": max_tokens} if max_tokens else {}
    resp = _client.chat.completions.create(model=MODELS[role], temperature=temperature,
                                           messages=messages, tools=tools, **kwargs)
    u = USAGE[role]
    u["calls"] += 1
    if resp.usage:
        u["input"] += resp.usage.prompt_tokens
        u["output"] += resp.usage.completion_tokens
    calls = resp.choices[0].message.tool_calls
    if not calls:
        return None
    args = calls[0].function.arguments
    return json.loads(args) if isinstance(args, str) else args


def chat(role: str, system: str, user: str, temperature: float = 0.0) -> str:
    """Make one independent call (system + one user message) and return the reply text."""
    return chat_messages(role, [{"role": "system", "content": system},
                                {"role": "user", "content": user}], temperature)
