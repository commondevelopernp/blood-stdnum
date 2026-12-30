# Security policy

Nicolás Porchia maintains the native Blood port. Security fixes target the `main` branch.

## Reporting a vulnerability

Use [GitHub's private reporting form](https://github.com/commondevelopernp/blood-stdnum/security/advisories/new). Include the affected module, commit, Blood version, operating system, a minimal synthetic input and the observed result. Keep credentials, real identity numbers and personal banking data out of reports and public issues.

## Automated checks

- Native tests exercise malformed text, input limits, invalid options and known examples. Differential testing uses a pinned Python reference and a fixed random seed.
- CI verifies that each revision belongs to the triggering Git history. Scheduled and manual checks run against the triggering commit. Jobs have read-only repository access and checkout credentials are discarded.
- CI verifies downloaded tools with SHA-256 and checks the locked dependencies in frozen mode. OSV receives the Git commit hashes from `package.lock`. An advisory for a locked commit fails the job.
- Trivy checks for secrets, known vulnerabilities and misconfigurations in supported files. High and critical findings fail the job. Zizmor checks GitHub Actions workflows at medium severity and above.
- CodeQL scans the Python comparison tool and GitHub Actions workflows. Dependabot checks action versions weekly. GitHub secret scanning and push protection are enabled.

CodeQL and Trivy do not analyze Blood semantics. Trivy does not recognize Blood's lockfile. An empty OSV response can mean that a commit has no indexed advisories or that OSV lacks coverage. Review the release notes and source changes for Blood and `regex` when updating them.

## Handling input

Local validation checks format rules. It cannot prove ownership, issuance or current registration. The library sends no data during local validation. Applications using [online lookups](ONLINE.md) control the network transport and must protect any sensitive identifiers they send.
