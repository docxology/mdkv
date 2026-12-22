# Search and Export: Exact Matching, Bounded Output

Regex search across selected tracks and languages enables cross‑cutting queries (e.g., beta‑flagged commentary in Spanish). With fixed document fields, track order and renderer versions, text exports are deterministic.

- Multi‑track Markdown: concatenates track bodies with informational attribution headers and supports filtering by track type.
- HTML: renders every `primary` track in document order by default. Pass `--types` to select other track types.
- File export: writes track contents to discrete `.md` files for downstream pipelines.

Using the multi-track `paper.mdkv` from the usage example, search the Russian
translation for its heading and export the primary and translation tracks. Patterns use
Python's regular expression syntax, and results report character offsets in
the original track text. The CLI writes a JSON list with the track ID, type,
language, offsets, and surrounding extract for each match. An invalid pattern
or a search deadline failure reports an error and exits with status 1.

```sh
uv run mdkv search paper.mdkv --pattern 'Резюме' --types translation --languages ru --limit 10
uv run mdkv export paper.mdkv --html --types primary,translation > translated.html
```

In Python, pass the filters by name to
`mdkv.search_document(doc, pattern, track_types=["translation"], languages=["ru"], limit=10)`.
The call returns a list of `SearchMatch` records. Invalid regex syntax raises
`re.error`. A deadline failure raises `TimeoutError`. For a page starting after
the first matching records, use `search_document_async` with `offset` and `limit`.

Combined export headers assist human attribution; they are not reversible identifiers for arbitrary bodies. Native conversion uses restricted Pandoc defaults; PDF requires trusted source and an existing engine.
