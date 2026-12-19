"""List the changes to the NAMO schema between two git commits.

    uv run python scripts/schema_diff.py OLD [NEW]

NEW defaults to HEAD. Prints Markdown, removals first; `--json` prints the same
changes as a list of objects instead.

The comparison is what a record sees, not the YAML text:

- classes added or removed, and each class's parent and `abstract` flag;
- the slots each class ends up with after inheritance and `slot_usage`, and
  each slot's range, `multivalued` and `required`. A slot that changes the same
  way on several classes is listed once, with the classes it is on;
- enums and their permissible values, including a value's parent and meaning;
- mappings on classes (exact, close, narrow, broad and related);
- prefixes.

A changed description of a class, slot, enum or enum value is listed as
reworded. Whether a rewording changes what the element covers, so that records
must change, is for a person to say; the diff cannot tell.

`alt_descriptions`, `structured_aliases`, comments and examples are not
compared.
"""

import argparse
import json
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

from linkml_runtime import SchemaView

SCHEMA = "src/namo/schema/namo.yaml"
MAPPING_KINDS = ("exact", "close", "narrow", "broad", "related")


def load(commit: str, schema: str) -> SchemaView:
    """The schema as it was at a commit."""
    text = subprocess.run(
        ["git", "show", f"{commit}:{schema}"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    path = Path(tempfile.mkdtemp()) / Path(schema).name
    path.write_text(text)
    return SchemaView(str(path))


def slot_shape(slot) -> dict:
    rng = slot.range
    if slot.any_of:
        rng = " | ".join(sorted(x.range for x in slot.any_of if x.range))
    return {
        "range": rng,
        "multivalued": bool(slot.multivalued),
        "required": bool(slot.required),
        "description": (slot.description or "").strip(),
    }


def snapshot(sv: SchemaView) -> dict:
    """The parts of a schema that the diff compares."""
    snap = {"classes": {}, "enums": {}, "prefixes": set(sv.schema.prefixes or {})}
    for name, cls in sv.all_classes(imports=False).items():
        snap["classes"][name] = {
            "is_a": cls.is_a,
            "abstract": bool(cls.abstract),
            "description": (cls.description or "").strip(),
            "slots": {s.name: slot_shape(s) for s in sv.class_induced_slots(name)},
            "mappings": {
                k: set(getattr(cls, f"{k}_mappings") or []) for k in MAPPING_KINDS
            },
        }
    for name, enum in sv.all_enums(imports=False).items():
        snap["enums"][name] = {
            "description": (enum.description or "").strip(),
            "values": {
                k: {
                    "is_a": v.is_a,
                    "meaning": v.meaning,
                    "description": (v.description or "").strip(),
                }
                if v
                else {"is_a": None, "meaning": None, "description": ""}
                for k, v in (enum.permissible_values or {}).items()
            },
        }
    return snap


def diff(old: dict, new: dict) -> list[dict]:
    """Each change from old to new: added, changed or removed."""
    out = []

    def add(change, element, what, **extra):
        out.append({"change": change, "element": element, "what": what, **extra})

    for kind, label in (("classes", "class"), ("enums", "enum")):
        for name in sorted(set(new[kind]) - set(old[kind])):
            add("added", name, label)
        for name in sorted(set(old[kind]) - set(new[kind])):
            add("removed", name, label)
    for p in sorted(new["prefixes"] - old["prefixes"]):
        add("added", p, "prefix")
    for p in sorted(old["prefixes"] - new["prefixes"]):
        add("removed", p, "prefix")

    # Pool slot changes across the classes that share them, so that one change
    # to a shared slot is one entry, not one per class.
    slot_added, slot_removed, slot_changed, slot_reworded = (
        defaultdict(list),
        defaultdict(list),
        defaultdict(list),
        defaultdict(list),
    )
    for name in sorted(set(old["classes"]) & set(new["classes"])):
        a, b = old["classes"][name], new["classes"][name]
        if a["is_a"] != b["is_a"]:
            add("changed", name, "parent class", before=a["is_a"], after=b["is_a"])
        if a["abstract"] != b["abstract"]:
            add("changed", name, "abstract", before=a["abstract"], after=b["abstract"])
        if a["description"] != b["description"]:
            add(
                "changed",
                name,
                "description reworded" if a["description"] else "description added",
            )
        for k in MAPPING_KINDS:
            for m in sorted(b["mappings"][k] - a["mappings"][k]):
                add("changed", name, f"{k} mapping added", after=m)
            for m in sorted(a["mappings"][k] - b["mappings"][k]):
                add("changed", name, f"{k} mapping removed", before=m)
        for s in set(b["slots"]) - set(a["slots"]):
            slot_added[s].append(name)
        for s in set(a["slots"]) - set(b["slots"]):
            slot_removed[s].append(name)
        for s in set(a["slots"]) & set(b["slots"]):
            for k in ("range", "multivalued", "required"):
                if a["slots"][s][k] != b["slots"][s][k]:
                    key = (s, k, str(a["slots"][s][k]), str(b["slots"][s][k]))
                    slot_changed[key].append(name)
            before, after = a["slots"][s]["description"], b["slots"][s]["description"]
            if before != after:
                label = "description reworded" if before else "description added"
                slot_reworded[(s, label)].append(name)

    for s, classes in sorted(slot_added.items()):
        add("added", s, "slot", on=sorted(classes))
    for s, classes in sorted(slot_removed.items()):
        add("removed", s, "slot", on=sorted(classes))
    for (s, k, before, after), classes in sorted(slot_changed.items()):
        add("changed", s, k, before=before, after=after, on=sorted(classes))
    for (s, label), classes in sorted(slot_reworded.items()):
        add("changed", s, label, on=sorted(classes))

    for name in sorted(set(old["enums"]) & set(new["enums"])):
        a, b = old["enums"][name]["values"], new["enums"][name]["values"]
        for v in sorted(set(b) - set(a)):
            add("added", f"{name}.{v}", "enum value")
        for v in sorted(set(a) - set(b)):
            add("removed", f"{name}.{v}", "enum value")
        for v in sorted(set(a) & set(b)):
            for k, label in (("is_a", "parent value"), ("meaning", "meaning")):
                if a[v][k] != b[v][k]:
                    add("changed", f"{name}.{v}", label, before=a[v][k], after=b[v][k])
            if a[v]["description"] != b[v]["description"]:
                add(
                    "changed",
                    f"{name}.{v}",
                    "description reworded"
                    if a[v]["description"]
                    else "description added",
                )
        if old["enums"][name]["description"] != new["enums"][name]["description"]:
            add("changed", name, "description reworded")
    return out


def markdown(changes: list[dict], old: str, new: str) -> str:
    lines = [f"# Schema changes from {old} to {new}"]
    for kind in ("removed", "changed", "added"):
        rows = [c for c in changes if c["change"] == kind]
        lines += ["", f"## {kind.capitalize()} ({len(rows)})", ""]
        for c in rows:
            text = f"- `{c['element']}` {c['what']}"
            if "before" in c and "after" in c:
                text += f": {c['before']} → {c['after']}"
            elif "before" in c or "after" in c:
                text += f": {c.get('before', c.get('after'))}"
            if c.get("on"):
                text += f" (on {', '.join(c['on'])})"
            lines.append(text)
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("old", help="the commit records currently validate against")
    parser.add_argument(
        "new",
        nargs="?",
        default="HEAD",
        help="the commit to compare it with (default HEAD)",
    )
    parser.add_argument(
        "--schema",
        default=SCHEMA,
        help=f"path to the schema in the repository (default {SCHEMA})",
    )
    parser.add_argument(
        "--json", action="store_true", help="print JSON instead of Markdown"
    )
    args = parser.parse_args()
    changes = diff(
        snapshot(load(args.old, args.schema)), snapshot(load(args.new, args.schema))
    )
    if args.json:
        json.dump(changes, sys.stdout, indent=1)
        print()
    else:
        print(markdown(changes, args.old, args.new))
    return 0


if __name__ == "__main__":
    sys.exit(main())
