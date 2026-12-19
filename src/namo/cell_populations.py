"""Check that a model system's cell populations agree with its own cell fields.

A model system that lists `cell_populations` keeps its own `cell_types`,
`cell_source`, `donor_tissue_state` and `donor_disease` as the values for all of
its cells. Each of those lists holds exactly the values its populations hold,
and every cell type has a population, so that a query on the system-level slots
finds every model with a value and no system-level value is left without the
cells it belongs to (namo#24). LinkML cannot state a rule across two lists, so
this module states it. NAMO's tests run it on the examples, and a registry that
holds NAMO records can run it on its own:

    from namo.cell_populations import disagreements
    problems = disagreements(model_system_as_a_dict)
"""

ENUM_SLOTS = ("cell_source", "donor_tissue_state")


def _ids(terms) -> set[str]:
    return {term["id"] for term in terms or []}


def _label(index: int, population: dict) -> str:
    cell_type = (population.get("cell_type") or {}).get("id", "no cell_type")
    return f"population {index + 1} ({cell_type})"


def disagreements(system: dict) -> list[str]:
    """Return how a model system's populations disagree with its own fields.

    An empty list means they agree, or the system lists no populations. Each
    problem names the population by its position and cell type, since one
    cell type can have two populations, from healthy and from diseased tissue.
    """
    populations = system.get("cell_populations") or []
    if not populations:
        return []
    problems = []
    labels = [_label(i, p) for i, p in enumerate(populations)]

    cell_types = _ids(system.get("cell_types"))
    if not cell_types:
        problems.append("the system lists cell_populations but no cell_types")
    covered = set()
    for label, population in zip(labels, populations):
        cell_type = (population.get("cell_type") or {}).get("id")
        covered.add(cell_type)
        if cell_types and cell_type not in cell_types:
            problems.append(
                f"{label}: its cell type is not one of the system's cell_types"
            )
    for cell_type in sorted(cell_types - covered):
        problems.append(f"cell_types: {cell_type} has no population")

    for slot in (*ENUM_SLOTS, "donor_disease"):
        on_system = (
            set(system.get(slot) or [])
            if slot in ENUM_SLOTS
            else _ids(system.get(slot))
        )
        held = set()
        for label, population in zip(labels, populations):
            values = (
                set(population.get(slot) or [])
                if slot in ENUM_SLOTS
                else _ids(population.get(slot))
            )
            held |= values
            for value in sorted(values - on_system):
                problems.append(f"{label}: {slot} {value} is not on the system")
        for value in sorted(on_system - held):
            problems.append(
                f"{slot}: {value} is on the system but no population holds it"
            )
    return problems
