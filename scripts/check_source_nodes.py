"""Look up the source node of every dynamic enum, and cache its label.

A dynamic enum's members are the terms below its `source_nodes`. If a source
node is obsolete, the enum quietly loses its members (OBI:0000094 left
SampleProcessingEnum with none). linkml-term-validator checks each `meaning` in
the schema, but not `source_nodes`, so this script does that part. Remove it
once https://github.com/linkml/linkml-term-validator/issues/86 is fixed.

`just validate-terms` runs it. It looks each node up in the ontology, through
the adapters in conf/oak_config.yaml, even when cache/ already has its label.
It saves the labels to cache/, where tests/test_terms.py reads them offline in
`just test`. It fails if a node is missing or obsolete, or if it cannot tell
whether a node is obsolete.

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


def check(node: str, lookup, cache) -> str | None:
    """The problem with a source node, or None if it is fine.

    `lookup` asks the ontology and never reads the cache, so a node that has
    left the ontology is not passed on the strength of an old cached label.
    """
    from linkml_term_validator.utils.oak_utils import get_prefix

    prefix = get_prefix(node)
    if prefix is None or lookup.get_adapter(prefix) is None:
        return "has no adapter for its prefix in the OAK config"
    label = lookup.get_label(node)
    if label is None:
        return "was not found"
    obsolete = lookup.is_obsolete(node)
    if obsolete is None:
        return f"could not be checked for obsolescence ({label!r})"
    if obsolete:
        return f"is obsolete ({label!r})"
    cache.save_to_cache(prefix, node, label)
    return None


def main(schema_path: str, oak_config: str, cache_dir: str) -> int:
    from linkml_term_validator.utils.oak_utils import OntologyAccess

    lookup = OntologyAccess(
        cache_labels=False, cache_dir=cache_dir, oak_config_path=oak_config
    )
    cache = OntologyAccess(cache_dir=cache_dir, oak_config_path=oak_config)
    failed = 0
    for enum_name, node in source_nodes(schema_path):
        problem = check(node, lookup, cache)
        if problem:
            print(f"error: {enum_name} source node {node} {problem}")
            failed = 1
        else:
            print(f"{enum_name}: {node} {lookup.get_label(node)!r}")
    return failed


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__.rstrip().rsplit("\n", 1)[-1])
    sys.exit(main(*sys.argv[1:]))
