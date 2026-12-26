# API reference directory — py-CIPro

## Purpose

`docs/api/` is the standard API documentation surface for the `py_cipro`
Python package. It indexes the generated Python API and links the existing
Python and Wolfram-language references.

## Key Files

- `README.md` — API overview and generator instructions.
- `index.md` — generated AST index of `src/py_cipro/` modules and symbols.
- `../../docs/python/api.md` — detailed Python binding reference.
- `../../docs/wolfram/api.md` — Wolfram Language interface reference.
- `../../docs/api.md` — API overview and choose-a-backend notes.

## Dependencies

- `scripts/build_api_docs.py` — generates and verifies `index.md`.
- `src/py_cipro/` — package source inspected by the generator.

## Development Guidelines

- Never hand-edit `index.md`; run `python scripts/build_api_docs.py --write`.
- Verify freshness with `python scripts/build_api_docs.py --check`.
- Keep cross-references to `docs/python/`, `docs/wolfram/`, and `docs/api.md` valid.
- Do not include secrets or machine-local paths in API documentation.
