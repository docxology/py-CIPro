# Verification — py-CIPro

These commands run from a clean checkout and prove the repository-standard and
repository-specific surfaces without network access (install the stack
dependencies first as described in the README or `docs/guides/getting-started.md`).

## Commands and what they prove

```bash
python -m unittest discover -s tests -v
python scripts/check_versioning.py --root .
python scripts/render_manuscript.py --root . --validate-only
python scripts/build_api_docs.py --check
python -m pytest --noconftest tests/test_repository_standard.py -q
```

| Surface | Verified by |
| --- | --- |
| Repository tests | `python -m unittest discover -s tests -v` |
| python scripts/check_intersections.py | Additional repository gate (see `docs/guides/testing.md`) |
| Versioning | `python scripts/check_versioning.py --root .` — version matches `pyproject.toml`, `CITATION.cff`, `CHANGELOG.md`, manuscript `paper.version`, and package/workspace manifests where present |
| Manuscript sources | `python scripts/render_manuscript.py --root . --validate-only` — listed sections exist, are non-empty, and contain no unresolved `{{token}}`/`<<TOKEN>>` placeholders |
| Rendered manuscript check (optional offline render) | `python scripts/render_manuscript.py --root . --formats md,html` then `python scripts/render_manuscript.py --root . --check` — outputs match `output/manuscript/render_manifest.json` digests |
| API docs | `python scripts/build_api_docs.py --check` compares `docs/api/index.md` with generator output |
| Repository-standard tests | `python -m pytest --noconftest tests/test_repository_standard.py -q` — required files, docs layout, README surfaces, manuscript contract, version alignment, and CI workflow presence |
| External compliance audit | `python scripts/check_compliance.py --root <repo>` from `docxology/template_docxology_public` — all required checks of the docxology public-repository standard |

CI runs `python -m unittest discover -s tests -v` (live-kernel tests are opt-in). The compliance job adds versioning, manuscript validation, API-doc freshness, and `tests/test_repository_standard.py`.

CI runs the commands above in `.github/workflows/`.

## Expected results

The Python package, citation, manuscript configuration and first versioned changelog heading agree on the development version. The archived 0.9.3 citation keeps its original DOI. The manuscript validator reports all checks passing;
the repository-standard tests pass; the repository's own test suite passes as
recorded in its CI or local run. Do not hand-edit generated artifacts such as
`docs/api/index.md` or `output/manuscript/render_manifest.json`.
