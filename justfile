# ============ Hint for for Windows Users ============

# On Windows the "sh" shell that comes with Git for Windows should be used.
# If it is not on path, provide the path to the executable in the following line.
#set windows-shell := ["C:/Program Files/Git/usr/bin/sh", "-cu"]

# ============ Variables used in recipes ============

# Load environment variables from config.public.mk or specified file
set dotenv-load := true
# set dotenv-filename := env_var_or_default("LINKML_ENVIRONMENT_FILENAME", "config.public.mk")
set dotenv-filename := x'${LINKML_ENVIRONMENT_FILENAME:-config.public.mk}'

# Set shebang line for cross-platform Python recipes (assumes presence of launcher on Windows)
shebang := if os() == 'windows' {
  'py'
} else {
  '/usr/bin/env python3'
}

# Environment variables with defaults
schema_name := env_var_or_default("LINKML_SCHEMA_NAME", "_no_schema_given_")
source_schema_dir := env_var_or_default("LINKML_SCHEMA_SOURCE_DIR", "")
config_yaml := if env_var_or_default("LINKML_GENERATORS_CONFIG_YAML", "") != "" {
  "--config-file " + env_var_or_default("LINKML_GENERATORS_CONFIG_YAML", "")
} else {
  ""
}
gen_doc_args := env_var_or_default("LINKML_GENERATORS_DOC_ARGS", "")
gen_java_args := env_var_or_default("LINKML_GENERATORS_JAVA_ARGS", "")
gen_owl_args := env_var_or_default("LINKML_GENERATORS_OWL_ARGS", "")
gen_pydantic_args := env_var_or_default("LINKML_GENERATORS_PYDANTIC_ARGS", "")
gen_ts_args := env_var_or_default("LINKML_GENERATORS_TYPESCRIPT_ARGS", "")

# Directory variables
src := "src"
dest := "project"
pymodel := src / schema_name / "datamodel"
source_schema_path := source_schema_dir / schema_name + ".yaml"
docdir := "docs/elements"  # Directory for generated documentation
merged_schema_path := "docs/schema" / schema_name + ".yaml"

# ============== Project recipes ==============

# List all commands as default command. The prefix "_" hides the command.
_default: _status
    @just --list

# Initialize a new project (use this for projects not yet under version control)
[group('project management')]
setup: _check-config _git-init install _git-add && _setup_part2
  git commit -m "Initialise git with minimal project" -a

_setup_part2: gen-project gen-doc
  @echo
  @echo '=== Setup completed! ==='
  @echo 'Various model representations have been created under directory "project". By default'
  @echo 'they are ignored by git. You decide whether you want to add them to git tracking or'
  @echo 'continue to git-ignore them as they can be regenerated if needed.'
  @echo 'For tracking specific subfolders, add !project/[foldername]/* line(s) to ".gitignore".'

# Install project dependencies
[group('project management')]
install:
  uv sync --group dev

# Updates project template and LinkML package
[group('project management')]
update: _update-template _update-linkml

# Clean all generated files
[group('project management')]
clean: _clean_project
  rm -rf tmp
  rm -rf {{docdir}}/*.md

# (Re-)Generate project and documentation locally
[group('model development')]
site: gen-project gen-doc schema-changes-page

# Deploy documentation site to Github Pages
[group('deployment')]
deploy: site
  mkd-gh-deploy

# Run all tests
[group('model development')]
test: _test-schema _test-python _test-examples _test-references _test-nam-definitions _test-change-notes

# Refresh the ontology definitions the schema quotes; adds them to cache/ (commit them)
[group('model development')]
refresh-quoted-definitions:
  # Fetches each ontology definition the schema quotes in alt_descriptions, as
  # tests/test_quoted_definitions.py checks them offline in `just test`. Run it
  # after quoting a definition, or to see whether a release has reworded one,
  # then commit cache/. Publisher quotes are not fetched; see namo#110.
  uv run python scripts/refresh_quoted_definitions.py

# Scaffold changes/PR.yaml, the note for this branch's schema changes (namo#108)
[group('model development')]
change-note pr:
  # Lists each element this branch changes against origin/main, with TODO for
  # the summary, reason and, on a removal, the migration. Group elements that
  # changed for one reason into one entry and delete what needs no note.
  uv run python scripts/schema_changes.py new {{pr}}

# Check the notes in changes/ against the schema diff of each merged pull request (needs gh)
[group('model development')]
check-changes pr="":
  # Fails on a note naming an element its pull request did not change, on a
  # removal with no note or no migration, and on a narrowing with no
  # migration. Give the number of an open pull
  # request to check its note against this branch's diff from origin/main too.
  # Needs gh and the git history back to the baseline, so it is not part of
  # `just test`; CI runs it as its own job on pull requests.
  uv run python scripts/schema_changes.py check {{ if pr != "" { "--pr " + pr } else { "" } }}

# Build docs/schema-changes/index.html from changes/ and the schema diff (needs gh)
[group('model development')]
schema-changes-page:
  uv run python scripts/schema_changes.py build

# List the schema changes between two commits: removals first, then changes, then additions
[group('model development')]
schema-diff old new="HEAD":
  # Compares what a record sees: classes, the slots each class ends up with and
  # their ranges, enums and their values, mappings and prefixes. A reworded
  # description is listed, but whether it changes what the element covers is
  # for a person to say. Example: `just schema-diff fe2ee69`. For JSON, run
  # the script directly: uv run python scripts/schema_diff.py --help
  uv run python scripts/schema_diff.py {{old}} {{new}}

# Check ontology terms in the schema and examples; adds new lookups to cache/ (commit them)
[group('model development')]
validate-terms:
  #!/usr/bin/env bash
  # Looks up each `meaning` in the schema's enums and each ontology term in the
  # examples (linkml-term-validator), as tests/test_terms.py checks them
  # offline in `just test`. Run it after adding a term, then commit cache/.
  # Known problems fail here too; tests/test_terms.py lists them. Each example
  # file is checked as the class named before the first "-" in its file name.
  set -uo pipefail
  failed=0
  uv run linkml-term-validator validate-schema \
    --config conf/oak_config.yaml --cache-dir cache {{source_schema_path}} || failed=1
  # linkml-term-validator does not check source_nodes, so this does, until
  # https://github.com/linkml/linkml-term-validator/issues/86 is fixed
  uv run python scripts/check_source_nodes.py \
    {{source_schema_path}} conf/oak_config.yaml cache || failed=1
  for cls in $(ls tests/data/valid/*.yaml | xargs -n1 basename | cut -d- -f1 | sort -u); do
    uv run linkml-term-validator validate-data tests/data/valid/"$cls"-*.yaml \
      --schema {{source_schema_path}} --target-class "$cls" \
      --config conf/oak_config.yaml --cache-dir cache || failed=1
  done
  exit $failed

# Run linting
[group('model development')]
lint:
  uv run linkml-lint {{source_schema_dir}}

# Generate md documentation for the schema
[group('model development')]
gen-doc: _gen-yaml
  uv run gen-doc {{gen_doc_args}} -d {{docdir}} {{source_schema_path}}

# Build docs and run test server (optional: port and/or address)
# Usage: just testdoc [port] or just testdoc [address:port]
[group('model development')]
testdoc server_config="": gen-doc schema-changes-page (_serve server_config)

# Generate the Python data models (dataclasses & pydantic)
gen-python:
  uv run gen-project -d  {{pymodel}} -I python {{source_schema_path}}
  uv run gen-pydantic {{gen_pydantic_args}} {{source_schema_path}} > {{pymodel}}/{{schema_name}}_pydantic.py

# Generate project files including Python data model
[group('model development')]
gen-project:
  uv run gen-project {{config_yaml}} -d {{dest}} {{source_schema_path}}
  mv {{dest}}/*.py {{pymodel}}
  uv run gen-pydantic {{gen_pydantic_args}} {{source_schema_path}} > {{pymodel}}/{{schema_name}}_pydantic.py
  uv run gen-java {{gen_java_args}} --output-directory {{dest}}/java/ {{source_schema_path}}
  @if [ ! ${{gen_owl_args}} ]; then \
    mkdir -p {{dest}}/owl && \
    uv run gen-owl {{gen_owl_args}} {{source_schema_path}} > {{dest}}/owl/{{schema_name}}.owl.ttl || true ; \
  fi
  @if [ ! ${{gen_ts_args}} ]; then \
    uv run gen-typescript {{gen_ts_args}} {{source_schema_path}} > {{dest}}/typescript/{{schema_name}}.ts || true ; \
  fi

# ============== Migrations recipes for Copier ==============

# Hidden command to adjust the directory layout on upgrading a project
# created with linkml-project-copier v0.1.x to v0.2.0 or newer.
# Use with care! - It may not work for customized projects.
_post_upgrade_v020: && _post_upgrade_v020py
  mv docs/*.md docs/elements

_post_upgrade_v020py:
    #!{{shebang}}
    import subprocess
    from pathlib import Path
    # Git move files from folder src to folder dest
    tasks = [
        (Path("src/docs/files"), Path("docs")),
        (Path("src/docs/templates"), Path("docs/templates-linkml")),
        (Path("src/data/examples"), Path("tests/data/")),
    ]
    for src, dest in tasks:
        for path_obj in src.rglob("*"):
            if not path_obj.is_file():
                continue
            file_dest = dest / path_obj.relative_to(src)
            if not file_dest.parent.exists():
                file_dest.parent.mkdir(parents=True)
            print(f"Moving {path_obj} --> {file_dest}")
            subprocess.run(["git", "mv", str(path_obj), str(file_dest)])
    print(
        "Migration to v0.2.x completed! Check the changes carefully before committing."
    )

# ============== Hidden internal recipes ==============

# Show current project status
_status: _check-config
  @echo "Project: {{schema_name}}"
  @echo "Source: {{source_schema_path}}"

# Check project configuration
_check-config:
    #!{{shebang}}
    import os
    schema_name = os.getenv('LINKML_SCHEMA_NAME')
    if not schema_name:
        print('**Project not configured**:\n - See \'.env.public\'')
        exit(1)
    print('Project-status: Ok')

# Update project template
_update-template:
  copier update --trust --skip-answered

# Update LinkML to latest version
_update-linkml:
  uv add linkml --upgrade-package linkml

# Validate the schema change notes in changes/ against their format (offline)
_test-change-notes:
  #!/usr/bin/env bash
  set -euo pipefail
  notes=$(ls changes/[0-9]*.yaml 2>/dev/null || true)
  [ -z "$notes" ] && exit 0
  uv run linkml-validate -s changes/schema/change_note.yaml -C ChangeNote $notes

# Test schema generation
_test-schema:
  uv run gen-project {{config_yaml}} -d tmp {{source_schema_path}}

# Run Python unit tests with pytest
_test-python: gen-python
  uv run python -m pytest

# Check that every reference in the examples exists and that its title is the
# publication's own (linkml-reference-validator). scripts/reference_check_plan.py
# groups the example files by class (the name before the first "-") and counts
# the titled references in each group. The validator reaches the references in
# a Dataset's model_systems because `references` is declared on ModelSystem.
# --no-full-text: a title needs only the publication's metadata, which keeps the
# committed references_cache/ small. (The CLI's default overrides the config
# file, so it is set here.) Drop it if quotes are added to references.
# Each class must check as many titles as its files hold. Fewer means some
# references were never checked: they sit where the validator does not look
# (a slot whose range is an abstract class), or the `implements` and `slot_uri`
# tags on Reference were lost. The check then fails rather than passing.
_test-references:
  #!/usr/bin/env bash
  set -euo pipefail
  plan=$(uv run python scripts/reference_check_plan.py tests/data/valid)
  total=0
  while IFS=$'\t' read -r cls expected files; do
    # shellcheck disable=SC2086  # $files is a space-separated list of paths
    out=$(uv run linkml-reference-validator validate data $files \
      --schema {{source_schema_path}} --target-class "$cls" --no-full-text 2>&1) \
      || { echo "$out"; exit 1; }
    echo "$out"
    checked=$(echo "$out" | sed -n 's/^ *Titles checked: *\([0-9][0-9,]*\)$/\1/p' | tr -d ,)
    if [ -z "$checked" ]; then
      echo "error: no \"Titles checked\" line in the validator's summary for $cls" >&2
      exit 1
    fi
    if [ "$checked" -ne "$expected" ]; then
      echo "error: $cls examples hold $expected titled references but the validator checked $checked;" \
        "the rest were never checked (are Reference.id and Reference.title still tagged?" \
        "is a reference under a slot whose range is an abstract class?)" >&2
      exit 1
    fi
    total=$((total + checked))
  done <<< "$plan"
  echo "Reference titles checked across all examples: $total"

# Check docs/background/nam-definitions.yaml: against its own schema, then
# every excerpt against the source it quotes (linkml-reference-validator, with
# full text, unlike _test-references), then that its history and its sources
# are each in date order. Sources whose licence allows it are read from the
# committed references_cache/; the NC3Rs and NCAC pages are not committed
# (see .gitignore) and are fetched live.
_test-nam-definitions:
  uv run linkml-validate -s docs/background/nam_definitions_schema.yaml \
    docs/background/nam-definitions.yaml
  uv run linkml-reference-validator validate data docs/background/nam-definitions.yaml \
    --schema docs/background/nam_definitions_schema.yaml \
    --target-class DefinitionCollection
  uv run python -c 'import sys, yaml; f = yaml.safe_load(open(sys.argv[1])); bad = [k for k in ("history", "sources") if [x["date"] for x in f.get(k, [])] != sorted(x["date"] for x in f.get(k, []))]; sys.exit("nam-definitions.yaml: not in date order: " + ", ".join(bad) if bad else 0)' docs/background/nam-definitions.yaml

# Run example tests. The console output (each example's input and re-emitted
# output, in no fixed order) is a log, so it goes to tmp/, which is not tracked.
_test-examples: _ensure_examples_output
  mkdir -p tmp
  uv run linkml-run-examples \
    --input-formats json \
    --input-formats yaml \
    --output-formats json \
    --output-formats yaml \
    --counter-example-input-directory tests/data/invalid \
    --input-directory tests/data/valid \
    --output-directory examples/output \
    --schema {{source_schema_path}} > tmp/linkml-run-examples.md

# Generate merged model
_gen-yaml:
  -mkdir -p docs/schema
  uv run gen-yaml {{source_schema_path}} > {{merged_schema_path}}

# Run documentation server with optional port/address configuration
_serve server_config="":
  #!/usr/bin/env bash
  if [ -z "{{server_config}}" ]; then
    uv run mkdocs serve
  elif [[ "{{server_config}}" =~ ^[0-9]+$ ]]; then
    # Just a port number
    uv run mkdocs serve --dev-addr 127.0.0.1:{{server_config}}
  else
    # Full address:port specification
    uv run mkdocs serve --dev-addr {{server_config}}
  fi

# Initialize git repository
_git-init:
  git init

# Add files to git
_git-add:
  git add .

# Commit files to git
_git-commit:
  git commit -m 'chore: just setup was run' -a

# Show git status
_git-status:
  git status

_clean_project:
    #!{{shebang}}
    import shutil, pathlib
    # remove the generated project files
    for d in pathlib.Path("{{dest}}").iterdir():
        if d.is_dir():
            print(f'removing "{d}"')
            shutil.rmtree(d, ignore_errors=True)
    # remove the generated python data model
    for d in pathlib.Path("{{pymodel}}").iterdir():
        if d.name == "__init__.py":
            continue
        print(f'removing "{d}"')
        if d.is_dir():
            shutil.rmtree(d, ignore_errors=True)
        else:
            d.unlink()

_ensure_examples_output:  # Ensure a clean examples/output directory exists
  -mkdir -p examples/output
  -rm -rf examples/output/*.*

# ============== Include project-specific recipes ==============

import "project.justfile"
