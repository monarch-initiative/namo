"""Ontology definitions the schema quotes, checked against the ontology.

A class that takes its definition from an ontology quotes it in
`alt_descriptions`, keyed by the ontology release. LinkML does not check such a
quote: nothing reads `alt_descriptions`, so a quote can be paraphrased, trimmed
or silently left behind by a new release.

These checks run offline, against cache/<ontology>/definitions.csv, as
tests/test_terms.py runs against cache/<ontology>/terms.csv. Refresh the cache
with `just refresh-quoted-definitions` and commit it.

Quotes from publishers are not checked here. OECD serves no retrievable full
text for its guidance documents, so the quotes from GD 34, the GLP Principles
and GIVIMP cannot be fetched and compared; namo#110 covers pinning those
sources locally instead.
"""

import csv
import re
import unicodedata
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).parent.parent
SCHEMA = REPO / "src" / "namo" / "schema" / "namo.yaml"
CACHE = REPO / "cache"

OBO_PURL = "http://purl.obolibrary.org/obo/"
# A quote defines the term a class maps to, whatever kind of mapping it is: a
# broad mapping, as Study's to OBI's investigation, still says which term.
MAPPING_KINDS = (
    "exact_mappings",
    "close_mappings",
    "broad_mappings",
    "narrow_mappings",
)

REFRESH = "run `just refresh-quoted-definitions` and commit cache/"


def normalise(text: str) -> str:
    """Fold the differences YAML line wrapping introduces, and nothing else.

    Line breaks and indentation come from how the quote is wrapped in the
    schema, so they are not differences in the text. Everything else is: a
    changed word, a dropped clause or a different quotation mark all fail.
    """
    text = unicodedata.normalize("NFKC", text)
    return re.sub(r"\s+", " ", text).strip()


def quoted_ontology_definitions():
    """(class name, prefix, CURIE, quoted text) for each quoted definition."""
    schema = yaml.safe_load(SCHEMA.read_text())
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
            found.append(
                (
                    class_name,
                    prefix,
                    mappings[0] if len(mappings) == 1 else None,
                    (value or {}).get("description", ""),
                )
            )
    return found


def cached_definitions(prefix: str) -> dict[str, str]:
    path = CACHE / prefix.lower() / "definitions.csv"
    if not path.exists():
        return {}
    with path.open(newline="") as handle:
        return {row["id"]: row["definition"] for row in csv.DictReader(handle)}


QUOTES = quoted_ontology_definitions()


def test_schema_quotes_an_ontology_definition():
    """Non-vacuity: these checks mean nothing if no quote is found to check."""
    assert QUOTES, (
        "no ontology definitions were found in the schema's alt_descriptions, so "
        "nothing below is checked; has the key format changed?"
    )


@pytest.mark.parametrize(
    "class_name,prefix,curie,quoted",
    QUOTES,
    ids=[f"{c}-{p}" for c, p, _, _ in QUOTES],
)
def test_quoted_definition_matches_the_ontology(class_name, prefix, curie, quoted):
    assert curie is not None, (
        f"{class_name} quotes a {prefix} definition in alt_descriptions but does not "
        f"have exactly one exact_ or close_mapping into {prefix}, so there is no way "
        f"to tell which term the quote is of"
    )

    cached = cached_definitions(prefix)
    assert cached, f"no cached {prefix} definitions to check against; {REFRESH}"
    assert curie in cached, (
        f"{class_name} quotes {curie} but no definition for it is cached; {REFRESH}"
    )

    assert normalise(quoted) == normalise(cached[curie]), (
        f"{class_name}'s alt_description is not {curie}'s definition as "
        f"{prefix} gives it.\n"
        f"  schema:   {normalise(quoted)}\n"
        f"  ontology: {normalise(cached[curie])}\n"
        f"Quote the definition as published, or drop the ontology key and say in a "
        f"comment that the wording is NAMO's own. If the ontology reworded it, {REFRESH}"
    )
