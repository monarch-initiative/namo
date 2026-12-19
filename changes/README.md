# Schema change notes

One file per pull request that changes the schema, named `<PR number>.yaml`,
holding only what a diff of the schema cannot show: why each change was made,
how records should migrate, and whether a reworded definition now covers less
(`narrows`). The format is `schema/change_note.yaml`.

What changed, the date, the merge commit and linked issues are not written
here. `just schema-changes-page` takes them from the schema diff, git and
GitHub and builds the full-width page `docs/schema-changes/index.html`. The
page is not committed; the docs deployment builds it.

A link to the page can fix the range it opens on, with `?from=<commit>&to=<commit>`,
for example
<https://monarch-initiative.github.io/namo/schema-changes/?from=fe2ee69&to=fc6302f>.
A commit may be short or full. Choosing a commit on the page updates the link.

    just change-note 123        # scaffold changes/123.yaml from this branch's diff
    just check-changes          # notes against the diff (needs gh and git history)
    just schema-changes-page    # rebuild the docs page

Notes start at `fe2ee69`, the commit nams-registry pins.
