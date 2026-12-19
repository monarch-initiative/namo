"""A model system's cell populations agree with its own cell fields (issue #24).

The rule is in namo.cell_populations, so that a registry holding NAMO records
can run it too; these tests run it on tests/data/valid/ and show what it
catches.
"""

from pathlib import Path

import pytest
import yaml

from namo.cell_populations import disagreements

REPO = Path(__file__).parent.parent
DATA_DIR_VALID = REPO / "tests" / "data" / "valid"


def _systems_with_populations() -> list[tuple[str, dict]]:
    found = []

    def walk(node, where):
        if isinstance(node, dict):
            if "cell_populations" in node:
                found.append((f"{where}: {node.get('id')}", node))
            for value in node.values():
                walk(value, where)
        elif isinstance(node, list):
            for item in node:
                walk(item, where)

    for path in sorted(DATA_DIR_VALID.glob("*.yaml")):
        walk(yaml.safe_load(path.read_text()), path.name)
    return found


# Read once, for the parameters, their ids and the count below.
SYSTEMS = _systems_with_populations()


def test_some_examples_list_cell_populations():
    assert len(SYSTEMS) >= 2


@pytest.mark.parametrize(
    "system", [s for _, s in SYSTEMS], ids=[name for name, _ in SYSTEMS]
)
def test_examples_agree_with_their_populations(system):
    assert disagreements(system) == []


def two_population_system(**changes) -> dict:
    """Tumour organoids with the patient's blood cells, as in the Dijkstra
    example, with any field replaced."""
    system = {
        "cell_types": [{"id": "CL:0001064"}, {"id": "CL:2000001"}],
        "cell_source": ["ADULT_STEM_CELL_DERIVED", "PRIMARY"],
        "donor_tissue_state": ["DISEASED"],
        "donor_disease": [{"id": "MONDO:0024331"}],
        "cell_populations": [
            {
                "cell_type": {"id": "CL:0001064"},
                "cell_source": ["ADULT_STEM_CELL_DERIVED"],
                "donor_tissue_state": ["DISEASED"],
                "donor_disease": [{"id": "MONDO:0024331"}],
            },
            {"cell_type": {"id": "CL:2000001"}, "cell_source": ["PRIMARY"]},
        ],
    }
    system.update(changes)
    return system


def test_the_unchanged_system_agrees():
    assert disagreements(two_population_system()) == []


def test_a_population_value_missing_from_the_system_is_caught():
    """It would hide the model from a query on the system-level slot."""
    system = two_population_system(cell_source=["ADULT_STEM_CELL_DERIVED"])
    assert disagreements(system) == [
        "population 2 (CL:2000001): cell_source PRIMARY is not on the system"
    ]


def test_a_system_value_no_population_holds_is_caught():
    """It would leave a value without the cells it belongs to."""
    system = two_population_system(
        cell_source=["ADULT_STEM_CELL_DERIVED", "PRIMARY", "IMMORTALIZED_CELL_LINE"]
    )
    assert disagreements(system) == [
        "cell_source: IMMORTALIZED_CELL_LINE is on the system but no population holds it"
    ]


def test_a_cell_type_without_a_population_is_caught():
    system = two_population_system(
        cell_types=[{"id": "CL:0001064"}, {"id": "CL:2000001"}, {"id": "CL:0000057"}]
    )
    assert disagreements(system) == ["cell_types: CL:0000057 has no population"]


def test_a_population_outside_the_cell_types_is_caught():
    system = two_population_system(cell_types=[{"id": "CL:0001064"}])
    assert disagreements(system) == [
        "population 2 (CL:2000001): its cell type is not one of the system's cell_types"
    ]


def test_populations_with_no_cell_types_are_caught():
    system = two_population_system(cell_types=[])
    assert disagreements(system)[0] == (
        "the system lists cell_populations but no cell_types"
    )


def test_two_populations_of_one_cell_type_are_told_apart():
    """Healthy and diseased fibroblasts are two populations of CL:0000057."""
    system = {
        "cell_types": [{"id": "CL:0000057"}],
        "cell_source": ["PRIMARY"],
        "donor_tissue_state": ["HEALTHY"],
        "cell_populations": [
            {
                "cell_type": {"id": "CL:0000057"},
                "cell_source": ["PRIMARY"],
                "donor_tissue_state": ["HEALTHY"],
            },
            {
                "cell_type": {"id": "CL:0000057"},
                "cell_source": ["PRIMARY"],
                "donor_tissue_state": ["DISEASED"],
            },
        ],
    }
    assert disagreements(system) == [
        "population 2 (CL:0000057): donor_tissue_state DISEASED is not on the system"
    ]


def test_a_system_without_populations_has_nothing_to_check():
    assert disagreements({"cell_source": ["PRIMARY"]}) == []
