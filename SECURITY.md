# Security Policy

## Supported versions

Security fixes target the latest release on `main` and the current minor
release series. Older releases may not receive fixes; upgrade to the current
version before reporting an issue that may already be resolved.

## Scope

MDKV parses untrusted ZIP, YAML and Markdown containers and runs a local
loopback web GUI. The [security model](docs/security.md) documents trust
boundaries, archive and YAML limits, loopback request checks, and native
converter behavior. Same-user hostile processes, authentication, encryption
and signatures are outside the supported security boundary.

## Reporting a vulnerability

Report vulnerabilities privately through GitHub's private vulnerability
reporting:

<https://github.com/docxology/mdkv/security/advisories/new>

Please do not open a public issue for a vulnerability report. Include the
affected version or commit, a minimal reproducer, the impact you observed,
and any relevant platform or environment details.

Private vulnerability reporting is enabled for this repository. Reports are
reviewed on a best-effort basis; maintainers will acknowledge the report,
coordinate a fix and release, and credit reporters when requested. Please
allow time for a fix before publicly disclosing the issue.
