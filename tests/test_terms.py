"""Ontology terms in the schema and the examples, checked with linkml-term-validator.

The checks run offline, against the lookups committed in cache/. A new term is
not in the cache, so it fails here until `just validate-terms` has looked it up
and the cache is committed. conf/oak_config.yaml says where each ontology is
looked up.
"""

import glob
import importlib.util
import os
from functools import cache
from pathlib import Path

import pytest
import yaml
from linkml_runtime import SchemaView

REPO = Path(__file__).parent.parent
SCHEMA = REPO / "src" / "namo" / "schema" / "namo.yaml"
CACHE = REPO / "cache"
OAK_CONFIG = REPO / "conf" / "oak_config.yaml"
DATA_DIR_VALID = REPO / "tests" / "data" / "valid"

ISSUE = "see https://github.com/monarch-initiative/namo/issues/51"

# Known problems, until they are fixed. strict: a test fails once its problem is
# fixed, so the entry is removed here when the fix lands.

# Enum values whose `meaning` label matches none of the value's name, title,
# description or aliases, while the right term is still being chosen. Add the
# term's label as an alias only when the term is right (not as a title:
# gen-pydantic names the Python enum member after the title).
SCHEMA_TERM_GAPS = {
    "SurfaceCoatingEnum.RGD_PEPTIDE": "NCIT:C13288 is RGD Motif; the term is being chosen in "
    "https://github.com/monarch-initiative/namo/issues/63",
}

# Example files with a CL id whose label is not the one given: either the id is
# for another cell type, or the label is an outdated one.
DATA_TERM_GAPS = {
    "ThreeDCellCulture-example-002": "CL:0002418 is not epithelial cell of ovary; the term is being chosen in "
    "https://github.com/monarch-initiative/namo/issues/64",
}


def gap(known: dict, key: str) -> list:
    if key in known:
        return [pytest.mark.xfail(reason=f"{known[key]} ({ISSUE})", strict=True)]
    return []


# ----------------------------------------------------------------- schema


@cache
def schema_issues() -> dict:
    """The validator's issues for the schema, by enum value."""
    from linkml_term_validator.models import ValidationConfig
    from linkml_term_validator.validator import EnumValidator

    config = ValidationConfig(cache_dir=CACHE, oak_config_path=OAK_CONFIG, offline=True)
    result = EnumValidator(config).validate_schema(SCHEMA)
    issues = {}
    for issue in result.issues:
        issues.setdefault(f"{issue.enum_name}.{issue.value_name}", []).append(issue)
    return issues


def enum_values_with_meaning():
    view = SchemaView(str(SCHEMA))
    for enum_name, enum_def in view.all_enums().items():
        for value_name, value in (enum_def.permissible_values or {}).items():
            if value.meaning:
                key = f"{enum_name}.{value_name}"
                yield pytest.param(key, id=key, marks=gap(SCHEMA_TERM_GAPS, key))


@pytest.mark.parametrize("key", enum_values_with_meaning())
def test_schema_meaning(key):
    """The value's `meaning` is a term whose label is the value's name or title."""
    problems = schema_issues().get(key, [])
    assert not problems, "\n".join(f"{p.message}: {p.actual_label!r}" for p in problems)


def load_check_source_nodes():
    spec = importlib.util.spec_from_file_location(
        "check_source_nodes", REPO / "scripts" / "check_source_nodes.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def schema_source_nodes():
    for enum_name, node in load_check_source_nodes().source_nodes(str(SCHEMA)):
        yield pytest.param(node, id=f"{enum_name}.{node}")


@pytest.mark.parametrize("node", schema_source_nodes())
def test_schema_source_node(node):
    """Each dynamic enum's source node exists and is not obsolete.

    scripts/check_source_nodes.py (in `just validate-terms`) asks the ontology
    whether a node is obsolete. Offline, the cached label is all there is, so
    this relies on the OBO convention that an obsolete term's label starts with
    "obsolete".
    """
    from linkml_term_validator.utils.oak_utils import OntologyAccess

    access = OntologyAccess(cache_dir=CACHE, oak_config_path=OAK_CONFIG, offline=True)
    label = access.get_label(node)
    assert label is not None, f"{node} is not in cache/; run `just validate-terms`"
    assert not label.lower().startswith("obsolete"), f"{node} is obsolete: {label!r}"


# ------------------------------------------------------------------- data


@cache
def data_validator():
    from linkml.validator import Validator
    from linkml_term_validator.plugins import BindingValidationPlugin, DynamicEnumPlugin

    options = {
        "cache_dir": str(CACHE),
        "oak_config_path": str(OAK_CONFIG),
        "offline": True,
    }
    return Validator(
        schema=str(SCHEMA),
        validation_plugins=[
            DynamicEnumPlugin(**options),
            BindingValidationPlugin(validate_labels=True, **options),
        ],
    )


def example_files():
    for path in sorted(glob.glob(os.path.join(DATA_DIR_VALID, "*.yaml"))):
        stem = Path(path).stem
        yield pytest.param(path, id=stem, marks=gap(DATA_TERM_GAPS, stem))


@pytest.mark.parametrize("filepath", example_files())
def test_example_terms(filepath):
    """Each term exists, is in the enum it is bound to, and has its ontology label.

    The file is checked as the class named before the first "-" in its name.
    """
    target_class = Path(filepath).stem.split("-")[0]
    instance = yaml.safe_load(Path(filepath).read_text())
    results = data_validator().validate(instance, target_class=target_class).results
    assert not results, "\n".join(r.message for r in results)
