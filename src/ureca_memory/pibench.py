"""Read π-Bench task files (chat parts only) and sort them into two categories.

- contextual:  the task depends on earlier sessions (`depends_on` in episode.yaml is not empty)
- independent: everything else

We only use the chat parts: the user's opening message, the hidden needs, and the checklist.
No Docker, no AppWorld.
"""
from pathlib import Path

import yaml

PIBENCH_DATA = Path(__file__).resolve().parents[2] / "pi-bench-src" / "repo" / "data"


TOOL_HINTS = ("appworld", "sandbox", "task directory", "workspace")


def needs_tools(raw: dict) -> bool:
    """True if the task expects tool calls (objectives.tools) or reading local files/apps.
    Our agent is chat-only, so these tasks are scored separately, not in the main PROC."""
    if (raw.get("objectives") or {}).get("tools"):
        return True
    text = raw["intent"]["initial_input"].lower()
    return any(h in text for h in TOOL_HINTS)


def load_persona(persona_dir: Path) -> list[dict]:
    episode = yaml.safe_load((persona_dir / "episode.yaml").read_text())
    deps = {t["task_id"]: t.get("depends_on") or [] for t in episode["tasks"]}
    needed_later = {d for ds in deps.values() for d in ds}   # tasks that later tasks build on

    tasks = []
    for t in episode["tasks"]:                                # keep the episode's order
        raw = yaml.safe_load((persona_dir / "tasks" / t["task_id"] / "task.yaml").read_text())
        tasks.append({
            "task_id": raw["task_id"],
            "persona": raw["user_id"],
            "title": raw.get("title", ""),
            "initial_input": raw["intent"]["initial_input"],
            "hidden_intents": [h["content"] for h in raw["intent"].get("hidden_intent") or []],
            "checklist": [c["criterion"] for c in (raw.get("objectives") or {}).get("checklist") or []],
            "depends_on": deps[raw["task_id"]],
            "category": "contextual" if deps[raw["task_id"]] else "independent",
            "is_earlier_session": raw["task_id"] in needed_later,   # an independent task that a contextual one builds on
            "needs_tools": needs_tools(raw),   # needs apps/files our chat-only agent doesn't have
        })
    return tasks


def load_all(data_dir: Path = PIBENCH_DATA) -> list[dict]:
    tasks = []
    for persona_dir in sorted(p for p in data_dir.iterdir() if (p / "episode.yaml").exists()):
        tasks += load_persona(persona_dir)
    return tasks


def summary() -> None:
    tasks = load_all()
    print(f"{'persona':<12} {'independent':>12} {'contextual':>11} {'hidden needs (ind / ctx)':>26}")
    for persona in sorted({t["persona"] for t in tasks}):
        ts = [t for t in tasks if t["persona"] == persona]
        ind = [t for t in ts if t["category"] == "independent"]
        ctx = [t for t in ts if t["category"] == "contextual"]
        hi = sum(len(t["hidden_intents"]) for t in ind)
        hc = sum(len(t["hidden_intents"]) for t in ctx)
        print(f"{persona:<12} {len(ind):>12} {len(ctx):>11} {hi:>17} / {hc}")
    ind = [t for t in tasks if t["category"] == "independent"]
    ctx = [t for t in tasks if t["category"] == "contextual"]
    print(f"{'TOTAL':<12} {len(ind):>12} {len(ctx):>11} "
          f"{sum(len(t['hidden_intents']) for t in ind):>17} / {sum(len(t['hidden_intents']) for t in ctx)}")
    earlier = sum(t["is_earlier_session"] for t in ind)
    print(f"\n{earlier} of the independent tasks are earlier sessions that a contextual task builds on.")


if __name__ == "__main__":
    summary()
