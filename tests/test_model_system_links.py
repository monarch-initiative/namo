"""A model system's references to studies and protocols name records that exist.

`studies` and `protocols` on ModelSystem are ids, not inlined objects, so a typo
or a record that was never written validates fine against the schema. These
tests resolve each id across all of tests/data/valid/, so a model system and the
study or protocol it names can be in different files.

`studies` is also how one study's use of a model system is recorded (issue #52):
the record describes the model system and the study holds what was specific to
that use. There is no flag marking a record as a method or a use, and no pointer
from one record to another, so there is nothing further here to check; two
records that follow the same method say so by naming the same protocol
(issue #77).
"""

from functools import cache
from pathlib import Path

import pytest
import yaml
from linkml_runtime import SchemaView

REPO = Path(__file__).parent.parent
SCHEMA = REPO / "src" / "namo" / "schema" / "namo.yaml"
DATA_DIR_VALID = REPO / "tests" / "data" / "valid"


@cache
def descendants(class_name: str) -> frozenset:
    view = SchemaView(str(SCHEMA))
    return frozenset(view.class_descendants(class_name))


@cache
def records() -> tuple[dict, dict, dict]:
    """Every model system, study and protocol in the examples, by id."""
    models, studies, protocols = {}, {}, {}

    def walk(node, key=None):
        if isinstance(node, dict):
            node_type = node.get("type")
            if "id" in node:
                if node_type in descendants("ModelSystem"):
                    models[node["id"]] = node
                elif node_type in descendants("Protocol"):
                    protocols[node["id"]] = node
                elif key == "studies":
                    studies[node["id"]] = node
            for k, v in node.items():
                walk(v, k)
        elif isinstance(node, list):
            for item in node:
                walk(item, key)

    for path in sorted(DATA_DIR_VALID.glob("*.yaml")):
        data = yaml.safe_load(path.read_text())
        if isinstance(data, dict) and "id" in data:
            # A file whose root is one record, named for its class.
            class_name = path.stem.split("-")[0]
            if class_name in descendants("Protocol"):
                protocols[data["id"]] = data
            elif path.stem.startswith("Study-"):
                studies[data["id"]] = data
        walk(data)
    return models, studies, protocols


def models_with(slot: str):
    models, _, _ = records()
    return [pytest.param(m, id=m["id"]) for m in models.values() if m.get(slot)]


def protocols_with(slot: str):
    _, _, protocols = records()
    return [pytest.param(p, id=p["id"]) for p in protocols.values() if p.get(slot)]


def test_examples_have_links_to_check():
    """The parametrized tests below are not vacuous."""
    assert models_with("studies"), "no example model system names a study"
    assert models_with("protocols"), "no example model system names a protocol"
    assert protocols_with("based_on"), "no example protocol names a base protocol"


@pytest.mark.parametrize("model", models_with("studies"))
def test_studies_are_study_records(model):
    """Each id in `studies` names a Study record."""
    _, studies, _ = records()
    missing = [s for s in model["studies"] if s not in studies]
    assert not missing, f"no Study record has the id(s) {missing}"


@pytest.mark.parametrize("model", models_with("protocols"))
def test_protocols_are_protocol_records(model):
    """Each id in `protocols` names a Protocol record."""
    _, _, protocols = records()
    missing = [p for p in model["protocols"] if p not in protocols]
    assert not missing, f"no Protocol record has the id(s) {missing}"


@pytest.mark.parametrize("protocol", protocols_with("based_on"))
def test_protocol_based_on_is_a_protocol_record(protocol):
    """A protocol variant's `based_on` names the protocol it is based on."""
    _, _, protocols = records()
    assert protocol["based_on"] in protocols, (
        f"no Protocol record has the id {protocol['based_on']}"
    )


@pytest.mark.parametrize("protocol", protocols_with("based_on"))
def test_protocol_is_not_based_on_itself(protocol):
    """A protocol is not its own base.

    `range: Protocol` cannot say that a protocol may not point at itself, and a
    record that did would describe a variant of nothing. One step of a cycle is
    all this catches; a longer cycle would need the graph walked.
    """
    assert protocol["based_on"] != protocol["id"], (
        f"{protocol['id']} names itself in `based_on`"
    )
