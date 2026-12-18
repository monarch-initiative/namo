"""Build, check and scaffold the schema changelog from notes and the schema diff.

PROTOTYPE (namo#108). Three commands:

    uv run python scripts/schema_changes.py build   # writes docs/schema-changes/index.html
    uv run python scripts/schema_changes.py check   # notes against the diff
    uv run python scripts/schema_changes.py new PR  # scaffolds changes/PR.yaml

What changed comes from scripts/schema_diff.py, run between consecutive merged
pull requests since BASELINE. Why, and how to migrate, come from the notes in
changes/<PR>.yaml. The date, merge commit, title and linked issues of each pull
request come from GitHub through `gh`, so build and check need it and network
access; neither is part of `just test`.
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import schema_diff

REPO = Path(__file__).parent.parent
NOTES = REPO / "changes"
PAGE = REPO / "docs" / "schema-changes" / "index.html"
TEMPLATE = Path(__file__).parent / "schema_changes_page.html"
GITHUB = "monarch-initiative/namo"
# The commit nams-registry pins (#85). Notes start here; earlier changes are in
# the git history only.
BASELINE = "fe2ee69"
SEVERITY = {"removed": 0, "changed": 1, "added": 2}


def git(*args) -> str:
    return subprocess.run(
        ["git", *args], check=True, capture_output=True, text=True, cwd=REPO
    ).stdout.strip()


def is_ancestor(a: str, b: str) -> bool:
    return (
        subprocess.run(
            ["git", "merge-base", "--is-ancestor", a, b], cwd=REPO, check=False
        ).returncode
        == 0
    )


def merged_prs(baseline: str, head: str) -> list[dict]:
    """Pull requests merged after baseline and reachable from head, oldest first."""
    out = subprocess.run(
        [
            "gh",
            "pr",
            "list",
            "--repo",
            GITHUB,
            "--state",
            "merged",
            "--base",
            "main",
            "--limit",
            "300",
            "--json",
            "number,title,mergedAt,mergeCommit,closingIssuesReferences",
        ],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    prs = []
    for p in json.loads(out):
        sha = (p.get("mergeCommit") or {}).get("oid")
        if (
            not sha
            or subprocess.run(
                ["git", "cat-file", "-e", sha],
                cwd=REPO,
                capture_output=True,
                check=False,
            ).returncode
        ):
            continue
        if is_ancestor(sha, head) and not is_ancestor(sha, baseline):
            prs.append(
                {
                    "pr": p["number"],
                    "title": p["title"],
                    "date": p["mergedAt"][:10],
                    "commit": sha[:7],
                    "issues": sorted(
                        i["number"] for i in p.get("closingIssuesReferences") or []
                    ),
                    "order": int(git("rev-list", "--count", f"{baseline}..{sha}")),
                }
            )
    return sorted(prs, key=lambda p: p["order"])


def snapshot(commit: str) -> dict:
    return schema_diff.snapshot(schema_diff.load(commit, schema_diff.SCHEMA))


def item_text(c: dict) -> str:
    text = c["what"]
    if "before" in c and "after" in c:
        text += f": {c['before']} → {c['after']}"
    elif "before" in c or "after" in c:
        text += f": {c.get('before', c.get('after'))}"
    if c.get("on"):
        text += f" (on {len(c['on'])} class{'es' if len(c['on']) != 1 else ''}: {', '.join(c['on'])})"
    return f"{c['change']} {text}"


def load_note(pr: int) -> list[dict]:
    path = NOTES / f"{pr}.yaml"
    return (
        (yaml.safe_load(path.read_text()) or {}).get("changes", [])
        if path.exists()
        else []
    )


def entries_for(pr: dict, items: list[dict]) -> tuple[list[dict], list[str]]:
    """Join one pull request's diff items with its note. Returns entries and problems."""
    problems, used = [], set()
    by_element = {}
    for i, c in enumerate(items):
        by_element.setdefault(c["element"], []).append(i)
    entries = []
    for n in load_note(pr["pr"]):
        hits = []
        for el in n["elements"]:
            if el not in by_element:
                problems.append(
                    f"#{pr['pr']}: note names {el}, which the diff does not list for this pull request"
                )
            hits += by_element.get(el, [])
        used.update(hits)
        found = [items[i] for i in hits]
        # An entry groups elements by reason, so one entry can mix change types,
        # as a replacement does. Each element keeps its own type; an element
        # with several diff items takes the most severe.
        element_kinds = {
            el: min(
                (items[i]["change"] for i in by_element.get(el, [])),
                key=SEVERITY.get,
                default="changed",
            )
            for el in n["elements"]
        }
        kinds = sorted(set(element_kinds.values()), key=SEVERITY.get)
        kind = kinds[0]
        if kind == "removed" and not n.get("migration"):
            problems.append(
                f"#{pr['pr']}: the entry for {', '.join(n['elements'])} covers a removal but has no migration"
            )
        entries.append(
            {
                **pr,
                "kind": kind,
                "kinds": kinds,
                "element_kinds": element_kinds,
                "elements": n["elements"],
                "summary": n["summary"],
                "reason": n.get("reason", ""),
                "migration": n.get("migration", ""),
                "narrows": bool(n.get("narrows")),
                "diff": [item_text(c) for c in found],
                "noted": True,
            }
        )
    for i, c in enumerate(items):
        if i in used:
            continue
        if c["change"] == "removed":
            problems.append(
                f"#{pr['pr']}: {c['element']} was removed and no note explains it"
            )
        entries.append(
            {
                **pr,
                "kind": c["change"],
                "kinds": [c["change"]],
                "element_kinds": {c["element"]: c["change"]},
                "elements": [c["element"]],
                "summary": item_text(c),
                "reason": "",
                "migration": "",
                "narrows": False,
                "diff": [],
                "noted": False,
            }
        )
    for e in entries:
        e.pop("order", None)
    return entries, problems


def collect(baseline: str, head: str, open_pr: int | None = None):
    prs = merged_prs(baseline, head)
    commits = [
        {
            "commit": git("rev-parse", "--short=7", baseline),
            "label": f"{baseline} (nams-registry pin)",
        }
    ]
    entries, problems = [], []
    prev_snap = snapshot(baseline)
    for p in prs:
        snap = snapshot(p["commit"])
        items = schema_diff.diff(prev_snap, snap)
        e, pr_problems = entries_for(p, items)
        entries += e
        problems += pr_problems
        # A pull request with a note stays in the range list even when its
        # schema diff is empty, so that its entries can be shown; `check`
        # reports the elements such a note names.
        if items or (NOTES / f"{p['pr']}.yaml").exists():
            commits.append(
                {
                    "commit": p["commit"],
                    "label": f"{p['commit']} · #{p['pr']} merged {p['date']}",
                }
            )
        prev_snap = snap
    noted = {e["pr"] for e in entries if e["noted"]}
    for path in NOTES.glob("*.yaml"):
        # The open pull request under check adds its own note before it is
        # merged; check() checks that note against the branch instead.
        if (
            path.stem.isdigit()
            and int(path.stem) not in {p["pr"] for p in prs}
            and int(path.stem) != open_pr
        ):
            problems.append(
                f"changes/{path.name}: no pull request #{path.stem} merged in this range (open, or before {baseline})"
            )
    return (
        {"baseline": baseline, "commits": commits, "entries": entries},
        problems,
        noted,
    )


def build(args) -> int:
    data, problems, _ = collect(args.baseline, args.head)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace(
        "</", "<\\/"
    )
    PAGE.parent.mkdir(parents=True, exist_ok=True)
    page = TEMPLATE.read_text().replace("__REPO__", f"https://github.com/{GITHUB}")
    PAGE.write_text(page.replace("/*__DATA__*/null", payload, 1))
    print(f"Wrote {PAGE.relative_to(REPO)}: {len(data['entries'])} entries")
    for p in problems:
        print(f"warning: {p}")
    return 0


def check(args) -> int:
    _, problems, _ = collect(args.baseline, args.head, open_pr=args.pr)
    if args.pr:
        # The open pull request is not merged, so collect() does not see it:
        # check its note against this branch's diff from main.
        base = git("merge-base", args.main, args.head)
        items = schema_diff.diff(snapshot(base), snapshot(args.head))
        _, pr_problems = entries_for({"pr": args.pr}, items)
        problems += pr_problems
    for path in sorted(NOTES.glob("*.yaml")):
        for n in load_note(int(path.stem)) if path.stem.isdigit() else []:
            if n.get("narrows") and not n.get("migration"):
                print(
                    f"warning: changes/{path.name}: {', '.join(n['elements'])} narrows but gives no migration"
                )
    for p in problems:
        print(f"error: {p}")
    print("Notes and diff agree." if not problems else f"{len(problems)} problem(s).")
    return 1 if problems else 0


def new(args) -> int:
    path = NOTES / f"{args.pr}.yaml"
    if path.exists():
        print(f"{path.relative_to(REPO)} exists; edit it instead.")
        return 1
    base = git("merge-base", "origin/main", "HEAD")
    items = schema_diff.diff(snapshot(base), snapshot("HEAD"))
    if not items:
        print("This branch changes nothing in the schema; no note is needed.")
        return 0
    lines = [
        f"# Note for pull request #{args.pr}. One entry per reason: merge the entries for",
        "# elements that changed for the same reason, including a replacement that removes",
        "# some elements and adds others. Then replace every TODO.",
        "changes:",
    ]
    by_element: dict[str, list[dict]] = {}
    for c in items:
        by_element.setdefault(c["element"], []).append(c)
    for element, changes in by_element.items():
        lines.append(f"  - elements: [{element}]")
        lines += [f"    # {item_text(c)}" for c in changes]
        lines += ["    summary: TODO", "    reason: TODO"]
        if any(c["change"] == "removed" for c in changes):
            lines.append("    migration: TODO")
    path.write_text("\n".join(lines) + "\n")
    print(f"Wrote {path.relative_to(REPO)} with {len(by_element)} entries to fill in.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("build", "check"):
        p = sub.add_parser(name)
        p.add_argument("--baseline", default=BASELINE)
        p.add_argument("--head", default="HEAD")
        if name == "check":
            p.add_argument(
                "--pr",
                type=int,
                help="also check changes/PR.yaml against this branch's diff from --main",
            )
            p.add_argument("--main", default="origin/main")
    p = sub.add_parser("new")
    p.add_argument("pr", type=int)
    args = parser.parse_args()
    return {"build": build, "check": check, "new": new}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
