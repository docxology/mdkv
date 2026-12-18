---
orphan: true
---

# Python API guide

Import application-facing objects and functions from `mdkv`. The
[generated API reference](../api.rst) lists signatures and module-level details.
Use the [CLI guide](../cli.md) for the command-line entry point.

| Task | Public API |
| --- | --- |
| Create and validate a document | `MDKVDocument`, `Track`, `validate_document`, and `validate_track`. The validators return lists of `ValidationIssue` objects. |
| Read and write a container | `load_mdkv` loads a document. `save_mdkv` validates and atomically replaces the destination. `save_mdkv_incremental` also performs a full rewrite and returns whether the prior destination was a valid container. |
| Search tracks | `search_document` returns `SearchMatch` values. Its asynchronous counterpart iterates a bounded page of results. Both report offsets in the original track text. |
| Export and compare | `to_markdown` and `to_html` build reader views. `export_to_files` writes separate artifacts, `diff_documents` reports changes, and `compute_stats` summarizes a document. |
| Convert reader views | `to_pdf`, `to_epub`, and `to_docx` require Pandoc. |

See the [format guide](../format.md) for the ZIP envelope and YAML manifest.
