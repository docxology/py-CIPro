# Getting started — py-CIPro

Python >= 3.11; install with `uv sync --locked` (or `python -m pip install -e .` for requests, sympy and wolframclient; optional Wolfram kernel for the Wolfram client tests). CI runs the unittest suite against the locked environment on Python 3.11-3.14.

## Repository layout

- `docs/` — documentation, guides, manuscript, API notes, release notes
- `tests/` — test suite
- `.github/workflows/` — continuous integration
- stack manifest: `pyproject.toml`

## First checks

```bash
python -m unittest discover -s tests -v
python scripts/check_versioning.py --root .
python scripts/render_manuscript.py --root . --validate-only
```

See [../verification.md](../verification.md) for what each command proves and
[../repository-standard.md](../repository-standard.md) for the standard.
