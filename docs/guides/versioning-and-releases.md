# Versioning and releases

The current MDKV development version is `2026.12.29`. Use `YYYY.MM.DD`
for a new development snapshot and append a numeric suffix for another
snapshot on the same day. This is the software version. The container
format retains its own compatibility rules.

Keep `pyproject.toml`, `uv.lock`, `mdkv.__version__`, `codemeta.json`,
`CITATION.cff`, the manuscript configuration and the planned changelog
heading in sync. Cite a snapshot by its commit. Add a top-level release
date only when the dated changelog entry is ready.

The previous citation records the [0.12.0 source](https://github.com/docxology/mdkv/commit/1dbad9a7997a23a964a6479e9dde9bfec6c1acd1)
merged on 2026-11-08. The [archived manuscript](https://doi.org/10.5281/zenodo.16790555)
has its own 2025 identity. Leave its bundled files in `paper/` intact.

Before release: regenerate derived docs, run tests, add release notes under
`docs/releases/`, and tag only with maintainer authorization. Never move or
delete tags or minted DOIs.
