"""Baseline memory: the memory design used by π-Bench's own agent (nanobot).

Copied from π-Bench, commit 4f545be, third_party/nanobot/nanobot/agent/memory.py
(Apache License 2.0; credit: the nanobot / π-Bench authors). Same tool definition, same
consolidation prompt and system message, same settings (temperature 0.1, max_tokens 4096).

How it works: at the end of each session an LLM REWRITES one free-form notes file
(MEMORY.md: "all existing facts plus new ones") and appends a short summary to HISTORY.md.
The agent is shown MEMORY.md as is (no labels, no scope, no dates, no current/past split).
HISTORY.md is only searchable with tools in nanobot; our agent is chat-only, so it is
saved for inspection but never shown to the agent.

FIXED: the research loop must never edit this file (it is the baseline).
"""
import json
from datetime import date
from pathlib import Path

import deepseek

# --- verbatim from nanobot/agent/memory.py ---
_SAVE_MEMORY_TOOL = [
    {
        "type": "function",
        "function": {
            "name": "save_memory",
            "description": "Save the memory consolidation result to persistent storage.",
            "parameters": {
                "type": "object",
                "properties": {
                    "history_entry": {
                        "type": "string",
                        "description": "A paragraph (2-5 sentences) summarizing key events/decisions/topics. "
                        "Start with [YYYY-MM-DD HH:MM]. Include detail useful for grep search.",
                    },
                    "memory_update": {
                        "type": "string",
                        "description": "Full updated long-term memory as markdown. Include all existing "
                        "facts plus new ones. Return unchanged if nothing new.",
                    },
                },
                "required": ["history_entry", "memory_update"],
            },
        },
    }
]
SYSTEM = "You are a memory consolidation agent. Call the save_memory tool with your consolidation of the conversation."
# ---------------------------------------------


class NanobotMemory:
    def __init__(self, folder: Path):
        self.memory_file = folder / "MEMORY.md"
        self.history_file = folder / "HISTORY.md"

    def read(self) -> str:
        return self.memory_file.read_text(encoding="utf-8") if self.memory_file.exists() else ""

    def context(self) -> str:
        """What the agent sees (nanobot puts this under '# Memory' in its system prompt)."""
        text = self.read()
        return f"## Long-term Memory\n{text}" if text else "- (nothing)"

    def consolidate(self, turns: list[dict], today: date) -> dict:
        """End of session: archive the whole conversation, like nanobot's archive_all on reset."""
        stamp = f"{today.isoformat()} 12:00"      # sessions have a date but no time
        lines = [f"[{stamp}] {'USER' if t['speaker'] == 'user' else 'ASSISTANT'}: {t['text']}"
                 for t in turns if t["text"]]
        current = self.read()
        prompt = f"""Process this conversation and call the save_memory tool with your consolidation.

## Current Long-term Memory
{current or "(empty)"}

## Conversation to Process
{chr(10).join(lines)}"""
        args = deepseek.chat_tool("writer", [{"role": "system", "content": SYSTEM},
                                             {"role": "user", "content": prompt}],
                                  _SAVE_MEMORY_TOOL, temperature=0.1, max_tokens=4096)
        if not args:
            return {"ok": False, "errors": ["model did not call save_memory"]}
        if entry := args.get("history_entry"):
            with open(self.history_file, "a", encoding="utf-8") as f:
                f.write(str(entry).rstrip() + "\n\n")
        changed = False
        if (update := args.get("memory_update")) and update != current:
            self.memory_file.write_text(update if isinstance(update, str) else json.dumps(update), encoding="utf-8")
            changed = True
        return {"ok": True, "changed": changed, "memory_chars": len(self.read())}
