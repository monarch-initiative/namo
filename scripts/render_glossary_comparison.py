"""Render docs/background/ncac-glossary-comparison.md as a standalone HTML page.

Usage: python scripts/render_glossary_comparison.py COMPARISON.md OUT.html

The markdown file is the source of truth. This script turns it into the page
the shared artifact is published from, and checks that every schema element
named in the table still exists. The "NAMO element" column is checked against
namo.yaml. The "In the registry" column is checked against the registry's
nam_records.yaml, and only when a nams-registry checkout sits beside this
repository. The script exits 1, after writing the page, if an element is gone.
"""

import html
import json
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
SCHEMA = REPO / "src/namo/schema/namo.yaml"
GITHUB = "https://github.com/monarch-initiative/namo/blob/main"
REGISTRY_SCHEMA = (
    REPO.parent / "nams-registry/src/nams_registry/schema/nam_records.yaml"
)
ELEMENT = re.compile(r"`([A-Z]\w*)(?:\.(\w+))?`")


def inline(text: str) -> str:
    """Convert the inline markdown this page uses: code, links, bold, italic."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", out)


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse(lines: list[str]) -> tuple[str, list[str], list[dict]]:
    """Return the title, the HTML blocks in order, and the table rows.

    The table's position among the blocks is marked with the string "TABLE".
    """
    title, blocks, rows = "", [], []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            blocks.append(f"<h2>{inline(line[3:].strip())}</h2>")
        elif line.startswith("|"):
            header = cells(line)
            i += 2  # skip the separator row
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(dict(zip(header, cells(lines[i]))))
                i += 1
            blocks.append("TABLE")
            continue
        elif line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            blocks.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif line.startswith("```"):
            code = []
            i += 1
            while not lines[i].startswith("```"):
                code.append(html.escape(lines[i]))
                i += 1
            blocks.append("<pre>" + "\n".join(code) + "</pre>")
        elif line.strip():
            blocks.append(f"<p>{inline(line)}</p>")
        i += 1
    return title, blocks, rows


def load(path: Path) -> dict:
    """Return a schema's classes and enums under one name each."""
    schema = yaml.safe_load(path.read_text())
    return {**(schema.get("classes") or {}), **(schema.get("enums") or {})}


def has(elements: dict, name: str, member: str) -> bool:
    element = elements.get(name)
    if element is None:
        return False
    return (
        not member
        or member in (element.get("attributes") or {})
        or member in (element.get("slots") or [])
        or member in (element.get("permissible_values") or {})
    )


def missing_elements(rows: list[dict]) -> list[str]:
    """Check each column against its own schema and name the schema that lacks an element.

    The "NAMO element" column is checked against namo.yaml alone. The "In the
    registry" column is checked against the registry's nam_records.yaml and
    then against namo.yaml, because registry records are typed with NAMO
    classes; it is not checked at all when no registry checkout is found.
    """
    namo = load(SCHEMA)
    columns = [("NAMO element", [("namo.yaml", namo)])]
    if REGISTRY_SCHEMA.exists():
        registry = load(REGISTRY_SCHEMA)
        columns.append(
            ("In the registry", [("nam_records.yaml", registry), ("namo.yaml", namo)])
        )
    else:
        print(
            f'"In the registry" column not checked, no schema at {REGISTRY_SCHEMA}',
            file=sys.stderr,
        )
    missing = []
    for row in rows:
        for column, schemas in columns:
            for name, member in ELEMENT.findall(row[column]):
                # A bare upper-case token is an enum value quoted on its own, e.g. `METHOD`.
                if not member and name.isupper():
                    continue
                if not any(has(elements, name, member) for _, elements in schemas):
                    element = name + ("." + member if member else "")
                    where = " or ".join(label for label, _ in schemas)
                    missing.append(
                        f"not in {where}: {element} ({row['Glossary term']})"
                    )
    return missing


PAGE = """<meta name="claude:viewport-fit-sides" content="cover">
<title>NCAC Glossary and NAMO</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>
/* Layout: a reading column of notes, then a full-width five-column comparison that stacks on phones. */
:root {
  --bg: #f7f8f6; --surface: #ffffff; --fg: #1b2420; --muted: #5d6a64; --rule: #d9dfdb;
  --accent: #0f6b5c; --code-bg: #edf1ee;
  --m-class: #0f6b5c; --m-slot: #2c6aa0; --m-partial: #9a6a00; --m-mention: #7a5a8c; --m-none: #a2463c;
  --sans: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, "SF Mono", Menlo, monospace;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #141917; --surface: #1c2320; --fg: #e4eae6; --muted: #9aa8a1; --rule: #2f3a35;
  --accent: #5fc4b1; --code-bg: #26302c;
  --m-class: #5fc4b1; --m-slot: #7fb4e3; --m-partial: #e0b354; --m-mention: #c3a3d6; --m-none: #ec9186;
  color-scheme: dark } }
:root[data-theme="dark"] {
  --bg: #141917; --surface: #1c2320; --fg: #e4eae6; --muted: #9aa8a1; --rule: #2f3a35;
  --accent: #5fc4b1; --code-bg: #26302c;
  --m-class: #5fc4b1; --m-slot: #7fb4e3; --m-partial: #e0b354; --m-mention: #c3a3d6; --m-none: #ec9186;
  color-scheme: dark }
body { background: var(--bg); color: var(--fg); font: 15px/1.55 var(--sans);
  padding-block: 32px 64px; padding-left: max(16px, env(safe-area-inset-left, 0px));
  padding-right: max(16px, env(safe-area-inset-right, 0px)); }
main { max-width: 1560px; margin: 0 auto; }
.prose { max-width: 68ch; }
h1 { font-size: 1.7rem; line-height: 1.2; font-weight: 600; margin: 0 0 12px; text-wrap: balance; }
h2 { font-size: 1.05rem; font-weight: 600; margin: 32px 0 8px; }
p, ul { margin: 0 0 10px; } ul { padding-left: 20px; } li { margin-bottom: 4px; }
a { color: var(--accent); }
code, pre { font-family: var(--mono); font-size: 0.86em; background: var(--code-bg); border-radius: 3px; }
code { padding: 1px 4px; overflow-wrap: anywhere; }
pre { padding: 10px 12px; overflow-x: auto; }
.controls { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 16px 0 12px; }
.controls input { font: inherit; color: var(--fg); background: var(--surface); border: 1px solid var(--rule);
  border-radius: 4px; padding: 6px 10px; flex: 1 1 220px; max-width: 320px; min-width: 0; }
.chip { font: inherit; font-size: 0.87rem; color: var(--fg); background: var(--surface); border: 1px solid var(--rule);
  border-radius: 999px; padding: 4px 12px; cursor: pointer; display: inline-flex; gap: 6px; align-items: center; }
.chip[aria-pressed="true"] { border-color: var(--fg); box-shadow: inset 0 0 0 1px var(--fg); }
.chip:focus-visible, .controls input:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.dot { width: 8px; height: 8px; border-radius: 50%; background: var(--c); }
.count { color: var(--muted); font-variant-numeric: tabular-nums; }
.grid { border-top: 1px solid var(--rule); }
.row { display: grid; grid-template-columns: 170px minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1.15fr); gap: 20px;
  padding: 14px 0; border-bottom: 1px solid var(--rule); }
.row > div { min-width: 0; }
.head { position: sticky; top: env(safe-area-inset-top, 0px); background: var(--bg); z-index: 1; padding: 8px 0;
  font-size: 0.75rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); }
.term { font-weight: 600; line-height: 1.3; }
.kind { color: var(--muted); font-size: 0.82rem; margin-top: 4px; }
.match { display: inline-flex; gap: 6px; align-items: center; font-size: 0.82rem; font-weight: 500; color: var(--c); margin-bottom: 6px; }
.group { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.group-label { font-size: 0.82rem; color: var(--muted); min-width: 64px; }
.quote { color: var(--fg); }
.element { margin-bottom: 6px; }
.empty { color: var(--muted); }
.label { display: none; font-size: 0.72rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); margin-bottom: 2px; }
.source { color: var(--muted); font-size: 0.9rem; }
#none { color: var(--muted); padding: 20px 0; }
@media (max-width: 1080px) {
  .row { grid-template-columns: minmax(0, 1fr); gap: 10px; }
  .head { display: none; } .label { display: block; }
}
</style>
<main>
<div class="prose"><h1>__TITLE__</h1>
<p class="source">Rendered from <a href="__GITHUB__/docs/background/ncac-glossary-comparison.md">ncac-glossary-comparison.md</a>
by <a href="__GITHUB__/scripts/render_glossary_comparison.py">render_glossary_comparison.py</a> in the NAMO repository on GitHub.
To change this page, edit the markdown file there.</p></div>
__BODY__
</main>
<script>
const ROWS = __ROWS__;
const GROUPS = [
  { key: "namo", label: "NAMO", kinds: ["Class", "Slot or enum value", "Partial", "Mentioned only", "None"] },
  { key: "registry", label: "Registry", kinds: ["Records", "Field", "Mentioned only", "None"] },
];
const COLOR = { "Class": "--m-class", "Records": "--m-class", "Slot or enum value": "--m-slot", "Field": "--m-slot",
  "Partial": "--m-partial", "Mentioned only": "--m-mention", "None": "--m-none" };
const active = { namo: new Set(), registry: new Set() };
const grid = document.getElementById("grid"), chips = document.getElementById("chips");
const search = document.getElementById("search"), none = document.getElementById("none");
const col = (label, inner) => `<div><div class="label">${label}</div>${inner}</div>`;
const match = m => `<div class="match" style="--c: var(${COLOR[m]})"><span class="dot"></span>${m}</div>`;
grid.innerHTML = `<div class="row head"><div>Glossary term</div><div>Glossary definition</div><div>NAMO</div><div>NAMs registry</div><div>Comparison</div></div>` +
  ROWS.map((r, i) => `<div class="row" data-i="${i}">
    <div><div class="term">${r.term}</div><div class="kind">${r.kind}</div></div>
    ${col("Glossary definition", `<div class="quote">${r.glossary}</div>`)}
    ${col("NAMO", match(r.namo) + (r.element ? `<div class="element">${r.element}</div><div>${r.definition}</div>` : ""))}
    ${col("NAMs registry", match(r.registry) + `<div>${r.inRegistry}</div>`)}
    ${col("Comparison", r.comparison)}</div>`).join("");
chips.innerHTML = GROUPS.map(g => `<div class="group"><span class="group-label">${g.label}</span>` + g.kinds.map(k =>
  `<button class="chip" type="button" aria-pressed="false" data-g="${g.key}" data-k="${k}" style="--c: var(${COLOR[k]})">
  <span class="dot"></span>${k} <span class="count">${ROWS.filter(r => r[g.key] === k).length}</span></button>`).join("") + `</div>`).join("");
function apply() {
  const q = search.value.trim().toLowerCase();
  let shown = 0;
  grid.querySelectorAll(".row[data-i]").forEach(el => {
    const r = ROWS[el.dataset.i];
    const ok = GROUPS.every(g => !active[g.key].size || active[g.key].has(r[g.key])) &&
      (!q || el.textContent.toLowerCase().includes(q));
    el.hidden = !ok; shown += ok;
  });
  none.hidden = shown > 0;
}
chips.addEventListener("click", e => {
  const b = e.target.closest(".chip"); if (!b) return;
  const on = b.getAttribute("aria-pressed") !== "true", set = active[b.dataset.g];
  b.setAttribute("aria-pressed", on); on ? set.add(b.dataset.k) : set.delete(b.dataset.k); apply();
});
search.addEventListener("input", apply);
</script>
"""

TABLE = """<div class="controls"><input id="search" type="search" placeholder="Search terms and definitions" aria-label="Search terms and definitions"></div>
<div id="chips" class="controls" style="flex-direction:column;align-items:flex-start"></div>
<div id="grid" class="grid"></div><p id="none" hidden>No terms match.</p>"""


def main() -> int:
    source, out = Path(sys.argv[1]), Path(sys.argv[2])
    title, blocks, rows = parse(source.read_text().splitlines())
    body = "".join(
        TABLE if b == "TABLE" else f'<div class="prose">{b}</div>' for b in blocks
    )
    data = [
        {
            "term": inline(r["Glossary term"]),
            "kind": inline(r["Kind"]),
            "glossary": inline(r["Glossary definition"]),
            "namo": r["NAMO match"],
            "element": inline(r["NAMO element"]),
            "definition": inline(r["NAMO definition"]),
            "registry": r["Registry match"],
            "inRegistry": inline(r["In the registry"]),
            "comparison": inline(r["Comparison"]),
        }
        for r in rows
    ]
    page = (
        PAGE.replace("__GITHUB__", GITHUB)
        .replace("__TITLE__", inline(title))
        .replace("__BODY__", body)
    )
    out.write_text(page.replace("__ROWS__", json.dumps(data).replace("</", "<\\/")))
    missing = missing_elements(rows)
    for m in missing:
        print(m, file=sys.stderr)
    print(f"{len(rows)} terms -> {out}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
