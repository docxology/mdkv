# Implications for Governance and Reproducibility

- Governance: Revision tracks and metadata can record editorial intent and review structure.
- Reproducibility: Fixed inputs and renderer versions support deterministic text exports, and the manifest records the document version.
- Interoperability: ubiquitous primitives (ZIP, YAML, Markdown).
- Editing: Separate tracks let collaborators compare language versions and commentary independently.
- Extensibility: add track types/exporters without core changes.
- Supply-chain clarity: explicit manifests, source hashes and runtime records make a specific bundle auditable; deterministic text composition is not a byte-reproducible build certification.

## Licensing and community

- **License**: Apache‑2.0. See [LICENSE](https://github.com/docxology/mdkv/blob/main/LICENSE) in the repository.
- **Source & issues**: development and issue tracking on the [GitHub repository](https://github.com/docxology/mdkv).
- **Contributions**: small, focused pull requests preferred; tests and docs alongside changes.

## Security and Privacy Considerations

- `.mdkv` bundles are not encrypted; sensitive content SHOULD be managed with appropriate transport and storage controls (e.g., encryption at rest, signed artifacts).
- `metadata` may contain personally identifiable information; producers SHOULD minimize PII and consumers SHOULD handle metadata under applicable policies.
- Track headers in exported Markdown are informational; avoid embedding secrets in headers or comments.
- Validation is minimal by design; distributors SHOULD layer additional checks where provenance and integrity are critical (e.g., checksums, signatures).

## Evidence and limitations of this methods description

The examples in this paper and `library/definitions/` are authored synthetic
demonstrations, not empirical datasets. This work reports no user study,
comparative benchmark, empirical validation of an active-inference model, or
measured improvement in governance, collaboration, cognition or merge-conflict rates. The use-case
benefits are design motivations and hypotheses, not experimental findings.

The [verification guide](https://github.com/docxology/mdkv/blob/main/docs/verification.md)
describes the tracked CI jobs and their runtime requirements. For the 0.12.0
implementation described here, use the [versioned source revision](https://github.com/docxology/mdkv/commit/1dbad9a7997a23a964a6479e9dde9bfec6c1acd1)
and its [passing CI run](https://github.com/docxology/mdkv/actions/runs/42513537263). That run
records two successful jobs, `build-test-docs` and
`minimum-supported-python`. The December 22, 2026 readback of the
[GitHub releases](https://github.com/docxology/mdkv/releases) and
[tags](https://github.com/docxology/mdkv/tags) found no v0.12.0 entry.
The latest listed GitHub release in that readback was
[v0.10.0](https://github.com/docxology/mdkv/releases/tag/v0.10.0).

The bundle metadata
in Appendix C records the specific builder revision, inputs, and package versions
used for a paper build. Statement coverage measures executed statements.
The repository's [security model](https://github.com/docxology/mdkv/blob/main/docs/security.md#threat-model)
describes the supported defensive boundaries. Its [implementation and verification evidence](https://github.com/docxology/mdkv/blob/main/docs/security.md#implementation-and-verification-evidence)
links the storage, search, export and GUI code with examples of project regression
checks. The linked CI receipt records the project's checks for the separately
identified 0.12.0 source revision. The paper bundle records the inputs to a separate
publication build.
History helpers are standalone in-memory objects; MDKV does not automatically
persist edits as revision history. Unknown ZIP members and unknown manifest keys
are not preserved by model-based save/load roundtrips.

## Cryptographic provenance and signing

- Manifest and track checksums: producers MAY compute SHA‑256 (or stronger) digests for each file and include them in `metadata` for integrity verification after transport.
- Container signing: producers MAY sign the `.mdkv` archive (e.g., using minisign or GPG) and distribute the signature alongside the artifact. Consumers SHOULD verify signatures prior to ingest in security‑sensitive contexts.
- Reproducibility scope: fixed document fields, track order and renderer versions give deterministic text exports. ZIP timestamps and bundle generation timestamps are not byte-reproducible build guarantees; published checksums verify the particular supplied artifacts, not independent rebuild identity.
- Threat model notes: code tracks are not executed by MDKV. The browser and container handling boundaries for 0.12.0 are documented in the linked security model.

## Interoperability and Migration Guidance

- Content SHOULD be authored in CommonMark‑compatible Markdown to maximize renderer compatibility.
- For downstream channels (PDF/EPUB), use `to_markdown()` with pandoc‑compatible flags/templates; retain track headers to assist provenance.
- When migrating legacy multi‑file projects, prefer one‑track‑per‑file mapping under `tracks/` and encode provenance in `metadata`.
