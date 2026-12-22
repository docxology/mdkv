# Background: Why Containerize Documents?

## Matroska (MKV): History and Technical Context

The [Matroska specification, RFC 9559](https://www.rfc-editor.org/rfc/rfc9559),
published in October 2024 by Steve Lhomme, Moritz Bunkus and Dave Rice, defines
an audiovisual container based on EBML. Its independently described tracks
provide a design analogy here, not evidence that a ZIP/YAML text format inherits
Matroska's streaming, recovery or interoperability properties.

MDKV does not implement Matroska or EBML. Historical adoption timelines are not
needed to establish the text-container design and are not evaluated in this work.

## MDKV and MKV: Orthogonal Domains, Shared Intuition

MDKV is not an MKV editor, wrapper, or derivative; it targets plaintext documents rather than multimedia. The similarity in names is intentional only insofar as both are “container‑centric” designs. MDKV borrows the intuition that many artifacts are multi‑track by nature, but it embraces a radically simpler substrate—[Markdown (CommonMark)](https://commonmark.org), [YAML](https://yaml.org/spec/), and [ZIP](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)—to maximize openness, inspectability, and compatibility with standard tooling. Where MKV multiplexes time‑based streams, MDKV co‑packages logically distinct textual layers.

## Why a textual container (vs. multimedia/EPUB/PDF)

- **Keep primitives simple**: plain Markdown + YAML + ZIP are ubiquitous, inspectable, and durable; no custom binary framing.
- **Multi‑track authorship, not playback**: MDKV is for co‑authoring and distributing textual layers in parallel; it is not a media streaming format.
- **Ordered text exports**: With fixed document fields, track order, and
  renderer versions, text composition is deterministic. ZIP and build
  timestamps can vary. See [export and reproducibility](https://github.com/docxology/mdkv/blob/0155accb4d2e25d90cd8b4d1a484c5e8226b1f52/docs/manuscript/13_reproducibility.md).
- **Toolchain leverage**: `to_markdown()` emits a combined Markdown view
  in document order, with optional track-type selection and metadata
  frontmatter. Tools such as [Pandoc](https://pandoc.org) can consume the
  Markdown for rendering. The attribution comments do not define a
  lossless import format. See [search and export](https://github.com/docxology/mdkv/blob/0155accb4d2e25d90cd8b4d1a484c5e8226b1f52/docs/manuscript/10_search_export.md).
- **External media references**: A `media_ref` track holds text naming or
  linking media maintained elsewhere. The reference text lives in the
  container. Referencing an asset does not package it.
- **Reviewable text**: Exported per-track Markdown files can be inspected
  and diffed with ordinary text tools.
- **Explicit document fields**: `manifest.yaml` describes the document
  and its tracks, and each track has a text member in the archive.
  Document round trips preserve modeled fields and text. Unknown
  members, YAML presentation, and ZIP attributes are outside that
  contract. See the [format reference](https://github.com/docxology/mdkv/blob/0155accb4d2e25d90cd8b4d1a484c5e8226b1f52/docs/format.md).
