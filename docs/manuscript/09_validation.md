# Validation, Integrity and Resource Bounds

The reference implementation enforces the baseline document rules with `validate_document`. It reports messages returned by custom track callbacks as editorial warnings. Document-wide profiles for policies such as translation coverage or required references are future work. Applications that need those policies enforce them separately. Appendix C shows the bundle metadata and checksums emitted by the paper builder.

## Common format and validation errors

- **Missing `primary` track**: Add at least one `primary` track; ensure `track_type: primary`.
- **Invalid track `path`**: Use a safe relative POSIX path under `tracks/` that satisfies the format chapter’s path rules. Include the referenced file in the container.
- **Unknown `track_type`**: Choose a track type listed in the data model, or one registered by your application.
- **Empty `authors`**: Provide at least one author string.
- **Malformed `created`**: Use ISO‑8601 (e.g., `2025-08-10T00:00:00Z`).
- **Duplicate `track_id`**: Ensure each `track_id` is unique; rename or remove conflicts.

When changing a track’s type, update any export filters that should continue selecting that track.
