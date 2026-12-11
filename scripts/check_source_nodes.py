"""Look up the source node of every dynamic enum, and cache its label.

A dynamic enum's members are the terms below its `source_nodes`. If a source
node is obsolete, the enum quietly loses its members (OBI:0000094 left
SampleProcessingEnum with none). linkml-term-validator checks each `meaning` in
the schema, but not `source_nodes`, so this script does that part.

`just validate-terms` runs it. It looks each node up through the adapters in
conf/oak_config.yaml and saves the labels to cache/, where tests/test_terms.py
reads them offline in `just test`. It fails if a node is missing or obsolete.

Usage: python scripts/check_source_nodes.py SCHEMA OAK_CONFIG CACHE_DIR
"""

import sys
from collections.abc import Iterator

from linkml_runtime import SchemaView


def source_nodes(schema_path: str) -> Iterator[tuple[str, str]]:
    """(enum name, source node) for each source node in the schema's enums.

    Covers an enum's own `reachable_from` and those under `include` and `minus`.
    """
    view = SchemaView(schema_path)
    for enum_name, enum_def in view.all_enums().items():
        for expression in [
            enum_def,
            *(enum_def.include or []),
            *(enum_def.minus or []),
        ]:
            if expression.reachable_from:
                for node in expression.reachable_from.source_nodes:
                    yield enum_name, node


def main(schema_path: str, oak_config: str, cache_dir: str) -> int:
    from linkml_term_validator.utils.oak_utils import OntologyAccess

    access = OntologyAccess(cache_dir=cache_dir, oak_config_path=oak_config)
    failed = 0
    for enum_name, node in source_nodes(schema_path):
        label = access.get_label(node)
        if label is None:
            print(f"error: {enum_name} source node {node} was not found")
            failed = 1
        elif access.is_obsolete(node):
            print(f"error: {enum_name} source node {node} is obsolete ({label!r})")
            failed = 1
        else:
            print(f"{enum_name}: {node} {label!r}")
    return failed


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
