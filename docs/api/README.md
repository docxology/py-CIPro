# API reference — py-CIPro

`docs/api/index.md` is generated from the `py_cipro` package source under
`src/py_cipro/` by `scripts/build_api_docs.py --write` using the Python AST (no
imports required). Never hand-edit the generated index; verify freshness with:

```bash
python scripts/build_api_docs.py --check
```

The generator lists every module file, public top-level functions, classes,
and public methods with signatures and docstring summaries.

## Additional interfaces and references

- Entry points and scripts: console scripts `py-cipro-cloud`, `py-cipro-dashboard`, `py-cipro-qualify`; scripts/ analysis and figure generators
- Repository guides: docs/python/api.md, docs/wolfram/api.md, docs/concordance.md, docs/installation.md
- Related documentation: [../documentation-index.md](../documentation-index.md) and [../manuscript/README.md](../manuscript/README.md)
- Overview and backend selection: [../api.md](../api.md)
