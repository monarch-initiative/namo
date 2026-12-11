"""Every prefix the schema declares is one the Bioregistry knows.

A prefix made up for the schema expands to IRIs that no one publishes, and the
OWL and JSON-LD outputs then assert mappings to terms that do not exist. That is
how `ISO10991:organ_on_chip` and the like got in (see
https://github.com/monarch-initiative/namo/issues/41). A standard with no
published term IDs belongs in `see_also` as a URL, not behind a prefix.

The check runs offline, against the Bioregistry prefixes that prefixmaps ships.
It compares prefix names only, ignoring case: the URLs prefixmaps gives for
many of them are web pages for browsing terms, not the namespaces that a term's
IRI is built from.
"""

from pathlib import Path

import pytest
import yaml
from prefixmaps import load_context

SCHEMA = Path(__file__).parent.parent / "src" / "namo" / "schema" / "namo.yaml"

# The schema's own namespaces, which no registry lists.
NOT_REGISTERED = {
    "namo": "NAMO's own namespace",
    "example": "for identifiers in examples",
}


def declared_prefixes():
    return list(yaml.safe_load(SCHEMA.read_text())["prefixes"])


@pytest.fixture(scope="module")
def bioregistry_prefixes():
    return {e.prefix.lower() for e in load_context("bioregistry").prefix_expansions}


@pytest.mark.parametrize("prefix", declared_prefixes())
def test_prefix_is_registered(prefix, bioregistry_prefixes):
    if prefix in NOT_REGISTERED:
        pytest.skip(NOT_REGISTERED[prefix])
    assert prefix.lower() in bioregistry_prefixes, (
        f"{prefix} is not in the Bioregistry; if it names a standard with no "
        "published term IDs, link the standard in `see_also` instead"
    )
