"""scripts/schema_diff.py reports each kind of change it claims to.

Two small schemas, before and after, differ in one way per kind of change; the
diff must report each one and nothing else.
"""

import importlib.util
from pathlib import Path

from linkml_runtime import SchemaView

REPO = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location(
    "schema_diff", REPO / "scripts" / "schema_diff.py"
)
schema_diff = importlib.util.module_from_spec(spec)
spec.loader.exec_module(schema_diff)

HEADER = """
id: https://example.org/s
name: s
prefixes:
  linkml: https://w3id.org/linkml/
  ex: https://example.org/
{extra_prefix}
default_prefix: ex
default_range: string
imports:
  - linkml:types
"""

OLD = (
    HEADER.format(extra_prefix="")
    + """
classes:
  Base:
    description: A base.
    attributes:
      source:
        range: string
        description: Where it came from.
      scope:
        range: string
  Kept:
    is_a: Base
  Gone:
    is_a: Base
enums:
  Source:
    permissible_values:
      A: {}
      B: {}
"""
)

NEW = (
    HEADER.format(extra_prefix="  OBI: http://purl.obolibrary.org/obo/OBI_")
    + """
classes:
  Base:
    description: A narrower base.
    attributes:
      source:
        range: Source
        multivalued: true
        description: How it was obtained.
      note:
        range: string
  Kept:
    is_a: Base
    close_mappings:
      - OBI:0000070
  Fresh:
    is_a: Base
enums:
  Source:
    permissible_values:
      A:
        description: The first.
      C:
        is_a: A
"""
)


def snap(text, tmp_path, name):
    path = tmp_path / f"{name}.yaml"
    path.write_text(text)
    return schema_diff.snapshot(SchemaView(str(path)))


def test_each_kind_of_change_is_reported(tmp_path):
    changes = schema_diff.diff(snap(OLD, tmp_path, "old"), snap(NEW, tmp_path, "new"))
    found = {(c["change"], c["element"], c["what"]) for c in changes}
    assert found == {
        ("added", "Fresh", "class"),
        ("removed", "Gone", "class"),
        ("added", "OBI", "prefix"),
        ("changed", "Base", "description reworded"),
        ("changed", "Kept", "close mapping added"),
        ("added", "note", "slot"),
        ("removed", "scope", "slot"),
        ("changed", "source", "range"),
        ("changed", "source", "multivalued"),
        ("changed", "source", "description reworded"),
        ("changed", "Source.A", "description added"),
        ("added", "Source.C", "enum value"),
        ("removed", "Source.B", "enum value"),
    }


def test_a_shared_slot_change_is_listed_once_with_its_classes(tmp_path):
    changes = schema_diff.diff(snap(OLD, tmp_path, "old"), snap(NEW, tmp_path, "new"))
    [rng] = [c for c in changes if c["element"] == "source" and c["what"] == "range"]
    assert rng["on"] == ["Base", "Kept"]
    assert (rng["before"], rng["after"]) == ("string", "Source")
