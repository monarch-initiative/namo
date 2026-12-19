"""A model system's cell populations agree with its own cell fields (issue #24).

`cell_populations` says which of a model's cells came from where. The model
system's own `cell_source`, `donor_tissue_state` and `donor_disease` stay the
values for all of its cells, so that a query on them finds every model with a
value whether or not it lists populations. That holds only if the system-level
lists hold every value its populations hold, and each population's cell type is
one of the system's `cell_types`. The schema cannot express either rule, so
these tests check them across tests/data/valid/.
"""

from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).parent.parent
DATA_DIR_VALID = REPO / "tests" / "data" / "valid"


def disagreements(system: dict) -> list[str]:
    """Return how a model system's populations disagree with its own fields."""
    problems = []
    cell_types = {c["id"] for c in system.get("cell_types") or []}
    for population in system.get("cell_populations") or []:
        cell_type = population["cell_type"]["id"]
        if cell_types and cell_type not in cell_types:
            problems.append(f"{cell_type} is not one of the system's cell_types")
        for slot in ("cell_source", "donor_tissue_state"):
            missing = set(population.get(slot) or []) - set(system.get(slot) or [])
            if missing:
                problems.append(
                    f"{cell_type}: {slot} {sorted(missing)} not on the system"
                )
        population_diseases = {d["id"] for d in population.get("donor_disease") or []}
        system_diseases = {d["id"] for d in system.get("donor_disease") or []}
        if population_diseases - system_diseases:
            problems.append(
                f"{cell_type}: donor_disease {sorted(population_diseases - system_diseases)}"
                " not on the system"
            )
    return problems


def systems_with_populations() -> list[tuple[str, dict]]:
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


def test_some_examples_list_cell_populations():
    assert len(systems_with_populations()) >= 2


@pytest.mark.parametrize(
    "system",
    [s for _, s in systems_with_populations()],
    ids=[name for name, _ in systems_with_populations()],
)
def test_system_fields_hold_every_population_value(system):
    assert disagreements(system) == []


def test_a_population_value_missing_from_the_system_is_caught():
    """A population whose source is not on the system would hide the model
    from a query on the system-level cell_source."""
    system = {
        "cell_types": [{"id": "CL:0001064"}, {"id": "CL:2000001"}],
        "cell_source": ["ADULT_STEM_CELL_DERIVED"],
        "donor_tissue_state": ["DISEASED"],
        "donor_disease": [{"id": "MONDO:0024331"}],
        "cell_populations": [
            {
                "cell_type": {"id": "CL:0001064"},
                "cell_source": ["ADULT_STEM_CELL_DERIVED"],
            },
            {"cell_type": {"id": "CL:2000001"}, "cell_source": ["PRIMARY"]},
            {"cell_type": {"id": "CL:0000057"}, "donor_tissue_state": ["HEALTHY"]},
        ],
    }
    assert disagreements(system) == [
        "CL:2000001: cell_source ['PRIMARY'] not on the system",
        "CL:0000057 is not one of the system's cell_types",
        "CL:0000057: donor_tissue_state ['HEALTHY'] not on the system",
    ]
