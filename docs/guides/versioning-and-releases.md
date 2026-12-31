# Versioning and releases — py-CIPro

Python development uses CalVer (`YYYY.MM.DD`, with an optional numeric revision).
The planned version 2026.12.30 has no release tag, release date or DOI.
Use the commit ID when citing work on this branch. The
[0.9.3 archive](https://doi.org/10.5281/zenodo.24352380) and the upstream
Wolfram CIPro v1.0 release retain their original identities.

Align `pyproject.toml`, the local package entry in `uv.lock`,
`src/py_cipro/__init__.py`, `CITATION.cff`, `codemeta.json`, `.zenodo.json`
and `docs/manuscript/config.yaml`. Use a heading such as
`## [2026.12.30] (planned)` below `## [Unreleased]` in `CHANGELOG.md`.

## Check consistency

```bash
python scripts/check_versioning.py --root .
```

## Release checklist

1. Confirm the version in every manifest above, replace the planned heading
   with a dated release heading and follow the [publication guide](../manuscript.md#cite-and-archive-a-version).
2. Add release notes under `docs/releases/v<version>.md`.
3. Run the test suite and `python scripts/check_versioning.py --root .`.
4. Run `python scripts/render_manuscript.py --root . --validate-only` and, when API
   docs are generated, `python scripts/build_api_docs.py --check`.
5. Open a pull request with validation evidence. Never move or delete tags,
   never mint DOIs without maintainer authorization, and never bypass failing
   gates.
