# Appendix B: Informational Headers, Local Exports and Tooling Checks

The informational header emitted in combined exports has the following shape. It does not distinguish literal header-like text in a track body and must not be used as a lossless parser:

```text
<!--\s+track:{track_id}\s+type:{track_type}\s+lang:{language}\s+-->
```

When language is unspecified, the literal text `None` is emitted for `{language}`.

## B.1 Local Markdown and PDF exports

To inspect the primary tracks with document metadata in YAML frontmatter,
write a local Markdown view:

```bash
uv run mdkv export paper.mdkv --types primary --metadata-header > primary.md
```

For PDF conversion, use the native export command on a trusted document.
It requires an installed Pandoc and TeX engine. It includes metadata
frontmatter and writes `paper.pdf` beside the input container.

```bash
uv run mdkv export paper.mdkv --format pdf --types primary
```

See [search and export](https://github.com/docxology/mdkv/blob/7836f9a84a627fe13fea91878a320209deb2ec82/docs/manuscript/10_search_export.md) for export selection and
[reproducibility](https://github.com/docxology/mdkv/blob/7836f9a84a627fe13fea91878a320209deb2ec82/docs/manuscript/13_reproducibility.md) for the scope of export guarantees.

## B.2 Inspect and verify

```bash
# show manifest summary and tracks
uv run mdkv info paper.mdkv | sed -n '1,60p'

# validate and list tracks
uv run mdkv validate paper.mdkv
uv run mdkv list-tracks paper.mdkv
```

## B.3 When to choose MDKV

- **You need layered authorship**: separate canonical text, translations, commentary, references, code listings, and revisions without branching the project.
- **You want auditable bundles**: fixed document inputs, track order, and renderer versions support deterministic text exports. Bundle timestamps can vary between builds.
- **You prefer plain text pipelines**: leverage Markdown/YAML and existing tools (git, grep, pandoc) rather than custom ecosystems.
- **You need selective exports**: tailor by track types or build explicit track views; direct language filtering is a search feature.
- **You need to be able to edit the document via multiple tools**: MDKV is a container for text, not a text editor.
- **You want to use an open source format to ensure long-term compatibility**: MDKV is a small, simple, modular, and well-documented format that is licensed under the Apache 2.0 license.

## B.4 Track descriptor summary

- `track_id`: string, unique within the document.
- `track_type`: a built-in name (`primary`, `translation`, `commentary`,
  `code`, `reference`, `media_ref`, or `revision`) or a custom name
  registered in the current Python process.
- `language`: string or null. Use a BCP-47 tag for linguistic tracks
  where practical.

See the [format chapter](https://github.com/docxology/mdkv/blob/7836f9a84a627fe13fea91878a320209deb2ec82/docs/manuscript/04_format.md) for the complete descriptor.
