"""Every change note says how records migrate where they need to (namo#108).

`changes/schema/change_note.yaml` validates each note's fields, but cannot make
`migration` required by the value of `narrows`: LinkML compiles that rule to a
comparison with the string "true", which a YAML boolean never equals. A
narrowed definition can leave old records typed as something they no longer
are, as a removal leaves them invalid, so an entry that narrows needs a
migration. This test checks it offline; `just check-changes` checks it again,
with the removals that only the schema diff can show.
"""

from pathlib import Path

import pytest
import yaml

NOTES = Path(__file__).parent.parent / "changes"


def entries():
    for path in sorted(NOTES.glob("[0-9]*.yaml")):
        for entry in yaml.safe_load(path.read_text())["changes"]:
            yield pytest.param(
                entry, id=f"{path.stem}:{','.join(entry['elements'])}"[:80]
            )


def narrowing_without_migration(entry: dict) -> bool:
    return bool(entry.get("narrows")) and not entry.get("migration")


@pytest.mark.parametrize("entry", entries())
def test_an_entry_that_narrows_gives_a_migration(entry):
    assert not narrowing_without_migration(entry)


def test_the_check_catches_a_narrowing_with_no_migration():
    assert narrowing_without_migration({"elements": ["X"], "narrows": True})
    assert not narrowing_without_migration(
        {"elements": ["X"], "narrows": True, "migration": "Retype as Y."}
    )
    assert not narrowing_without_migration({"elements": ["X"]})
