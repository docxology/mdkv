# Appendix A: Glossary

- MDKV: Multitrack Markdown container defined by this specification.
- Track: A named, typed Markdown layer within an MDKV document (e.g., `primary`, `translation`).
- Manifest: YAML file at the root of the container that indexes tracks and captures metadata.
- Round-trip: reconstruction of the modeled document fields and track text.
  The JSON representation uses `MDKVDocument.to_dict()` and
  `MDKVDocument.from_dict()`. Use the full ordered track list to retain every
  track. Combined Markdown is a presentation export.
- Conformance: Degree to which an implementation satisfies normative requirements in this document.
