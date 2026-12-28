"""Structured memory store (v0).

Each entry: content | type | scope | since | expiry | status, plus replaced_by.
Rules:
- never delete; superseded entries point to their replacement
- the agent sees CURRENT (active) entries and PAST (expired) entries
- superseded entries are hidden (they are outdated, not just finished)
- important dates should also be written inside `content`, not only in labels
"""
import json
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path

TYPES = {"preference", "goal", "fact", "situation", "rule", "todo"}   # rule = safety / hard rule (always apply)
BASES = {"", "stated", "inferred"}      # "" = not recorded (older configs)
FIRMNESS = {"", "firm", "soft"}
STATUSES = {"active", "superseded", "expired"}


@dataclass
class Entry:
    id: str
    content: str
    type: str
    scope: str
    since: str = ""          # date the entry was learned (YYYY-MM-DD), or "" if unknown
    expiry: str = "never"   # last day the entry is current (YYYY-MM-DD), or "never" = no known end
    status: str = "active"
    replaced_by: str = ""
    basis: str = ""          # stated (user said it) | inferred (assistant's guess) | "" not recorded
    firmness: str = ""       # firm (always applies) | soft (habit that may change with the situation)

    def __post_init__(self):
        if self.type not in TYPES:
            raise ValueError(f"type must be one of {TYPES}, got {self.type!r}")
        if self.status not in STATUSES:
            raise ValueError(f"status must be one of {STATUSES}, got {self.status!r}")
        if self.basis not in BASES:
            raise ValueError(f"basis must be one of {BASES}, got {self.basis!r}")
        if self.firmness not in FIRMNESS:
            raise ValueError(f"firmness must be one of {FIRMNESS}, got {self.firmness!r}")
        if self.since:
            date.fromisoformat(self.since)    # raises an error if not a real date
        if self.expiry != "never":
            date.fromisoformat(self.expiry)


class MemoryStore:
    def __init__(self, path: str | Path | None = None):
        self.path = Path(path) if path else None   # None = keep in memory only
        self.entries: list[Entry] = []
        if self.path and self.path.exists():
            self.entries = [Entry(**d) for d in json.loads(self.path.read_text())]

    def save(self) -> None:
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(json.dumps([asdict(e) for e in self.entries], indent=2))

    def get(self, entry_id: str) -> Entry:
        for e in self.entries:
            if e.id == entry_id:
                return e
        raise KeyError(entry_id)

    def add(self, content: str, type: str, scope: str, since: str = "",
            expiry: str = "never", basis: str = "", firmness: str = "") -> Entry:
        entry = Entry(f"m{len(self.entries) + 1}", content, type, scope, since, expiry,
                      basis=basis, firmness=firmness)
        self.entries.append(entry)
        return entry

    def supersede(self, old_id: str, content: str, since: str = "", type: str | None = None,
                  scope: str | None = None, expiry: str = "never", basis: str = "",
                  firmness: str = "") -> Entry:
        """Replace an entry: the old one is kept but marked superseded."""
        old = self.get(old_id)
        new = self.add(content, type or old.type, scope or old.scope, since, expiry,
                       basis or old.basis, firmness or old.firmness)
        old.status, old.replaced_by = "superseded", new.id
        return new

    def end(self, entry_id: str, today: date) -> Entry:
        """End an entry early (e.g. "my knee is fine now", or a soft note that was a one-off)."""
        e = self.get(entry_id)
        if e.status != "active":
            raise ValueError(f"{entry_id} is not active")
        e.status, e.expiry = "expired", today.isoformat()
        return e

    def confirm(self, entry_id: str) -> Entry:
        """A soft note came up again: it is now firm."""
        e = self.get(entry_id)
        if e.status != "active":
            raise ValueError(f"{entry_id} is not active")
        e.firmness = "firm"
        return e

    def expire_old(self, today: date) -> list[str]:
        """Mark active entries whose expiry date has passed. Returns their ids."""
        expired = []
        for e in self.entries:
            if e.status == "active" and e.expiry != "never" and date.fromisoformat(e.expiry) < today:
                e.status = "expired"
                expired.append(e.id)
        return expired

    def current(self, today: date) -> list[Entry]:
        self.expire_old(today)
        return [e for e in self.entries if e.status == "active"]

    def past(self, today: date) -> list[Entry]:
        self.expire_old(today)
        return [e for e in self.entries if e.status == "expired"]


# --- Turning memory into text for the agent ---

def _labels(e: Entry) -> str:
    parts = [e.type, e.scope]
    if e.basis:                                      # only shown when the writer recorded it
        parts.append("user said" if e.basis == "stated" else "my guess")
    if e.firmness:
        parts.append("always" if e.firmness == "firm" else "usually, may change")
    if e.since:
        parts.append(f"since {e.since}")
    if e.expiry != "never":                          # only show an end date if there is one
        parts.append(f"{'ended' if e.status == 'expired' else 'ends'} {e.expiry}")
    return "[" + " | ".join(parts) + "]"


def format_structured(store: MemoryStore, today: date) -> str:
    current = [f"- {_labels(e)} {e.content}" for e in store.current(today)]
    past = [f"- {_labels(e)} {e.content}" for e in store.past(today)]
    text = "Current:\n" + ("\n".join(current) or "- (nothing)")
    if past:
        text += "\n\nPast (no longer current):\n" + "\n".join(past)
    return text


def _tag(e: Entry) -> str:
    """Short tag for the grouped display: how sure, and when it ends."""
    parts = ["soft, seen once" if e.firmness == "soft" else "firm"]
    if e.since:
        parts.append(f"since {e.since}")
    if e.expiry != "never":
        parts.append(f"{'ended' if e.status == 'expired' else 'ends'} {e.expiry}")
    return "[" + " | ".join(parts) + "]"


def format_grouped(store: MemoryStore, today: date) -> str:
    """Harness display: ALWAYS APPLY (rules), ACTIVE NOW (dated / to-dos), then one section per scope."""
    current = store.current(today)
    always = [e for e in current if e.type == "rule"]
    active = [e for e in current if e.type != "rule" and (e.expiry != "never" or e.type in ("todo", "situation"))]
    rest = [e for e in current if e not in always and e not in active]
    out = []
    def section(title, es):
        out.append(title + "\n" + "\n".join(f"  - {e.content} {_tag(e)}" for e in es))
    if always:
        section("ALWAYS APPLY", always)
    if active:
        section("ACTIVE NOW (deadlines, trips, to-dos)", active)
    groups: dict[str, list[Entry]] = {}
    for e in rest:
        groups.setdefault(e.scope.strip().upper() or "OTHER", []).append(e)
    for title, es in groups.items():
        section(title, es)
    past = store.past(today)
    if past:
        section("PAST (no longer current)", past)
    return "\n\n".join(out) or "- (nothing yet)"


def format_plain(store: MemoryStore, today: date) -> str:
    """Baseline: the same visible sentences, no labels and no sections."""
    entries = store.current(today) + store.past(today)
    return "\n".join(f"- {e.content}" for e in entries) or "- (nothing yet)"


def memory_prompt(store: MemoryStore, today: date, structured: bool = True, display: str = "flat") -> str:
    body = (format_grouped if structured and display == "grouped" else
            format_structured if structured else format_plain)(store, today)
    return (
        f"Today's date is {today.isoformat()}.\n"
        "What you know about the user from earlier sessions:\n\n"
        f"{body}"
    )
