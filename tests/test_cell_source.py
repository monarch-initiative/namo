"""cell_source can be queried across the examples (issue #24).

`cell_source` takes values from CellSourceEnum, so a question such as "which
models use primary cells" is a lookup and not a text search. IPSC_DERIVED and
ESC_DERIVED are children of PSC_DERIVED, so "which models are
pluripotent-derived" asks for PSC_DERIVED and its descendants. These tests ask
both questions of tests/data/valid/.
"""

from functools import cache
from pathlib import Path

import yaml
from linkml_runtime import SchemaView

REPO = Path(__file__).parent.parent
SCHEMA = REPO / "src" / "namo" / "schema" / "namo.yaml"
DATA_DIR_VALID = REPO / "tests" / "data" / "valid"


@cache
def view() -> SchemaView:
    return SchemaView(str(SCHEMA))


@cache
def sources_by_id() -> dict:
    """The cell_source values of every example record that gives any, by id."""
    found = {}

    def walk(node):
        if isinstance(node, dict):
            if "cell_source" in node:
                found[node["id"]] = frozenset(node["cell_source"])
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    for path in sorted(DATA_DIR_VALID.glob("*.yaml")):
        walk(yaml.safe_load(path.read_text()))
    return found


def with_source(*values: str) -> set:
    return {i for i, sources in sources_by_id().items() if sources & set(values)}


def pluripotent() -> set:
    """PSC_DERIVED and every value below it."""
    return {"PSC_DERIVED"} | set(
        view().permissible_value_descendants("PSC_DERIVED", "CellSourceEnum")
    )


def test_pluripotent_values_are_children_of_psc_derived():
    assert pluripotent() == {"PSC_DERIVED", "IPSC_DERIVED", "ESC_DERIVED"}


def test_primary_models_are_found_in_every_format():
    primary = with_source("PRIMARY")
    # a 2D culture, a co-culture, an organ chip and a tissue chip
    assert {
        "twodcellculture:001",
        "coculture:001",
        "organonchip:001",
        "tissueonchip:002",
    } <= primary
    assert "twodcellculture:003" not in primary


def test_pluripotent_query_finds_ipsc_and_esc_models():
    found = with_source(*pluripotent())
    assert "organoid:001" in found  # IPSC_DERIVED
    assert "twodcellculture:002" in found  # ESC_DERIVED
    assert "twodcellculture:001" not in found  # PRIMARY


def test_a_model_with_two_sources_answers_both_queries():
    assert sources_by_id()["coculture:003"] == {"IPSC_DERIVED", "PRIMARY"}
    assert "coculture:003" in with_source("PRIMARY")
    assert "coculture:003" in with_source(*pluripotent())


def test_cell_line_models_are_found_in_2d_and_3d():
    """There is no cell line class: the format is the class and the line is the cell_source."""
    lines = with_source("IMMORTALIZED_CELL_LINE")
    assert {"twodcellculture:003", "threedcellculture:003"} <= lines
    assert "CellLineModel" not in view().all_classes()
