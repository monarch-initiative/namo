"""Refresh the cached ontology definitions that the schema quotes.

A class that quotes an ontology's definition keeps it in `alt_descriptions`,
keyed by the ontology release it was read from. Nothing in LinkML checks such a
quote against the ontology, so this script fetches each one and writes it to
cache/<ontology>/definitions.csv, which tests/test_quoted_definitions.py then
checks offline, the way tests/test_terms.py checks cache/<ontology>/terms.csv.

Run it after quoting an ontology definition, or to see whether a release has
reworded one, then commit the cache.

    uv run python scripts/refresh_quoted_definitions.py

OECD and other publisher quotes are not handled here: their sources serve no
retrievable full text, so they cannot be fetched (namo#110).
"""

import csv
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml
from oaklib import get_adapter

REPO = Path(__file__).parent.parent
SCHEMA = REPO / "src" / "namo" / "schema" / "namo.yaml"
CACHE = REPO / "cache"
OAK_CONFIG = REPO / "conf" / "oak_config.yaml"

# An alt_descriptions key is an ontology release when it is an OBO PURL. The
# term it defines is the class's own mapping into that ontology.
OBO_PURL = "http://purl.obolibrary.org/obo/"
# A quote defines the term a class maps to, whatever kind of mapping it is: a
# broad mapping, as Study's to OBI's investigation, still says which term.
MAPPING_KINDS = (
    "exact_mappings",
    "close_mappings",
    "broad_mappings",
    "narrow_mappings",
)


def quoted_ontology_definitions(schema: dict) -> list[tuple[str, str, str, str]]:
    """(class name, ontology prefix, term CURIE, quoted text) for each quote."""
    found = []
    for class_name, class_def in (schema.get("classes") or {}).items():
        for key, value in (class_def.get("alt_descriptions") or {}).items():
            if not key.startswith(OBO_PURL):
                continue
            prefix = key[len(OBO_PURL) :].split("/")[0].upper()
            mappings = [
                m
                for key in MAPPING_KINDS
                for m in (class_def.get(key) or [])
                if m.startswith(f"{prefix}:")
            ]
            if len(mappings) != 1:
                raise SystemExit(
                    f"error: {class_name} quotes {prefix} in alt_descriptions but has "
                    f"{len(mappings)} mappings into {prefix}; exactly one "
                    f"is needed to say which term the quote defines"
                )
            found.append(
                (class_name, prefix, mappings[0], (value or {}).get("description", ""))
            )
    return found


def main() -> int:
    schema = yaml.safe_load(SCHEMA.read_text())
    adapters = yaml.safe_load(OAK_CONFIG.read_text())["ontology_adapters"]
    quotes = quoted_ontology_definitions(schema)
    if not quotes:
        print("No ontology definitions are quoted in the schema.")
        return 0

    by_prefix: dict[str, dict[str, str]] = {}
    for class_name, prefix, curie, _ in quotes:
        if prefix not in adapters:
            raise SystemExit(
                f"error: {class_name} quotes {prefix}, which conf/oak_config.yaml does "
                f"not list, so there is nowhere to look it up"
            )
        by_prefix.setdefault(prefix, {})[curie] = class_name

    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for prefix, curies in sorted(by_prefix.items()):
        adapter = get_adapter(adapters[prefix])
        rows = []
        for curie in sorted(curies):
            definition = adapter.definition(curie)
            if not definition:
                raise SystemExit(
                    f"error: {adapters[prefix]} gives no definition for {curie}, quoted "
                    f"by {curies[curie]}"
                )
            print(f"{curie}  ({curies[curie]})\n  {definition}\n")
            rows.append({"id": curie, "definition": definition, "retrieved": now})

        out = CACHE / prefix.lower() / "definitions.csv"
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", newline="") as handle:
            writer = csv.DictWriter(
                handle, fieldnames=["id", "definition", "retrieved"]
            )
            writer.writeheader()
            writer.writerows(rows)
        print(f"wrote {out.relative_to(REPO)} ({len(rows)} definitions)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
