# Search and Export: Exact Matching, Bounded Output

Regex search across selected tracks and languages enables cross‑cutting queries (e.g., beta‑flagged commentary in Spanish). With fixed document fields, track order and renderer versions, text exports are deterministic.

- Multi‑track Markdown: concatenates track bodies with informational attribution headers and supports filtering by track type.
- HTML: renders every `primary` track in document order by default. Pass `--types` to select other track types.
- File export: writes track contents to discrete `.md` files for downstream pipelines.

These capabilities support reproducible publishing.

Using the multi-track `paper.mdkv` from the usage example, search the Russian
translation for its heading and export the primary and translation tracks. Patterns use
Python's regular expression syntax, and matches report offsets in the original
track text. A search that exceeds its deadline reports an error.

```sh
uv run mdkv search paper.mdkv --pattern 'Резюме' --types translation --languages ru --limit 10
uv run mdkv export paper.mdkv --html --types primary,translation > translated.html
```

In Python, pass the filters by name to
`mdkv.services.search.search_document(doc, pattern, track_types=["translation"], languages=["ru"], limit=10)`.

Combined export headers assist human attribution; they are not reversible identifiers for arbitrary bodies. Native conversion uses restricted Pandoc defaults; PDF requires trusted source and an existing engine.
