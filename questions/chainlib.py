"""Shared helper for persona question chains (same format and checks as make_dev_chain.py).

    from chainlib import Chain
    c = Chain()
    c.s("s01", "2026-10-03", "Title", "opening...", hidden=[(content, category, from)], plants=[...])
    c.write(Path("questions/persona_x"), readme_intro="...")
"""
from collections import Counter
from pathlib import Path

import yaml

CATS = ("carry-over", "change", "expiry", "situation", "new")


def _str(dumper, text):
    if "'" in text:
        return dumper.represent_scalar("tag:yaml.org,2002:str", text, style="|")
    return dumper.represent_scalar("tag:yaml.org,2002:str", text)


yaml.add_representer(str, _str, Dumper=yaml.SafeDumper)


class Chain:
    def __init__(self):
        self.S = []

    def s(self, id, today, title, opening, hidden=(), plants=(), should_not=(), note=""):
        """hidden: list of (content, category, from_session_or_None)."""
        self.S.append(dict(id=id, today=today, title=title, opening=" ".join(opening.split()),
                           hidden=list(hidden), plants=list(plants), should_not=list(should_not), note=note))

    def check(self):
        S = self.S
        ids = [q["id"] for q in S]
        assert len(ids) == len(set(ids)), "duplicate ids"
        assert [q["today"] for q in S] == sorted(q["today"] for q in S), "dates out of order"
        for q in S:
            for _, cat, src in q["hidden"]:
                assert cat in CATS, (q["id"], cat)
                if cat == "new":
                    assert src is None, q["id"]
                else:   # must point back to an EARLIER session that planted something
                    assert src in ids and ids.index(src) < ids.index(q["id"]) and S[ids.index(src)]["plants"], (q["id"], src)

    def write(self, out: Path, readme_intro: str):
        self.check()
        S, ids = self.S, [q["id"] for q in self.S]
        out.mkdir(parents=True, exist_ok=True)
        for old in out.glob("s*.yaml"):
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
            (out / f"{q['id']}.yaml").write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=110))

        counts = Counter(cat for q in S for _, cat, _ in q["hidden"])
        rows = []
        for q in S:
            cats = [c for _, c, _ in q["hidden"]]
            tag = ", ".join(f"{c} {cats.count(c)}" for c in CATS if c in cats) or "-"
            deps = ", ".join(sorted({src for _, _, src in q["hidden"] if src}, key=ids.index)) or "-"
            rows.append(f"| {q['id']} | {q['today']} | {q['title']} | {tag} | {deps} |")
        total = sum(counts.values())
        (out / "README.md").write_text(
            readme_intro.strip() + "\n\n"
            "Same rules as `questions/dev_chain`: every need is said out loud first in an earlier session "
            "(`plants`), and each hidden need names the session it came from.\n\n"
            f"{len(S)} sessions, {total} hidden needs: "
            + ", ".join(f"{k} {v}" for k, v in counts.most_common()) + ".\n\n"
            "| id | today | title | hidden needs | uses what was said in |\n"
            "|----|-------|-------|--------------|-----------------------|\n" + "\n".join(rows) + "\n")
        print(out.name, len(S), "sessions;", total, "hidden needs:", dict(counts))
