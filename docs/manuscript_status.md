# Manuscript status

The authored paper, references, and graphical abstract live in
`docs/manuscript/`. The canonical native build composes those numbered
sections, including `99_references.md`, into a `primary` track and copies the
references section into a separate `references` track. A custom
`--markdown` input yields a separate references track only when the
builder finds a case-insensitive `## References` heading line with a
nonempty extracted body. Pinned Template stages render and validate the
standalone PDF and HTML from the same canonical source.

The archived PDF, container, and bundled outputs remain under `paper/`.
See [publication build instructions](publication.md) for fresh local output.
