# CVE4u Agent Guidelines

This file provides essential project context and pointers for AI assistants working on **CVE4u**.

## 1. Domain & Problem Context

**CVE4u** helps CTF (*Capture The Flag*) players and challenge creators work with public vulnerability data (CVEs) instead of searching NVD, CVE.org, and exploit databases manually.

For full domain background (CTF reconnaissance, CVE JSON 5, NVD, CPE, version ranges, software versions, CVSS, CWE, and data sources), read the [CVE4u Wiki](https://github.com/JJ/CVE4u/wiki):

- [Capture the flag](https://github.com/JJ/CVE4u/wiki/Capture-the-flag)
- [Domain concepts](https://github.com/JJ/CVE4u/wiki/Domain-concepts)
- [Data sources](https://github.com/JJ/CVE4u/wiki/Data-sources)
- [Glossary](https://github.com/JJ/CVE4u/wiki/Glossary)

## 2. Project Workflow & Architecture

- **User Stories & Milestones:** Product requirements come from User Stories (`#65` HU002 for CTF players, `#66` HU003 for challenge creators) and are organized into milestones:
  - `[M2] Domain model`: Pure, immutable data models in `src/cve4u/` using Pydantic `BaseModel` with `ConfigDict(frozen=True)` (one primary class per module, free of business logic and JSON-parsing concerns).
  - `[M3] CVE matching logic`: Business logic built on top of M2 models, verified by automated `pytest` suites in `tests/`.
- **Issues & Pull Requests:** Product features trace back to User Stories through issues, while maintenance, tooling, and documentation issues (such as `#134`) may be opened directly. Issues describe a concrete problem without proposing a solution (see [`.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md`](.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md)). Every PR must address an open issue (`Closes #<issue_number>`) using [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md). Do not implement unlinked features.

## 3. Repository Rules & Verification

Follow the project's single sources of truth rather than duplicating them here:

- **Contribution & Git Rules:** [`docs/rules.md`](docs/rules.md) (branch naming, templates, labels, reviews, language rules, and commit conventions).
- **CI Workflows & Commands:** [`docs/workflows.md`](docs/workflows.md) and [`pyproject.toml`](pyproject.toml).

Run local checks from the repository root before pushing:

- Sync environment: `uv sync --locked`
- Python lint (`ruff`): `uv run poe lint`
- Tests (`pytest`): `uv run poe test`
- Markdown lint (`markdownlint-cli2`): `uv run poe lint-md`
