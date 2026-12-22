# Introduction

Authoring, collaboration, and publishing workflows routinely involve a canonical text, translations, audience-specific commentary, references, code examples, and revision notes. These layers often change on different schedules. The central question is how to preserve a document’s conceptual unity while keeping its layers separately editable and selectable for rendering.

MDKV stores those layers in one ZIP container, with a YAML manifest and an independent Markdown file per track. Built-in names include `primary`, `translation`, `commentary`, `code`, `reference`, `media_ref`, and `revision`. An exporter can select tracks for a particular view. Reviewers can use ordinary text comparison tools on the extracted track files.

The design draws on the container ideas of an explicit manifest, independent tracks, and a defined round trip for modeled fields and track text. The reference implementation exposes a CLI and a local GUI. The discussion covers the model and validation rules, the separation of storage and services, synthetic use cases, and build metadata and checksums for the supplied publication artifacts.
