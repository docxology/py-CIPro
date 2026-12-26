# Testing — py-CIPro

## Main test command

```bash
python -m unittest discover -s tests -v
```

CI runs `python -m unittest discover -s tests -v` (live-kernel tests are opt-in). The compliance job adds versioning, manuscript validation, API-doc freshness, and `tests/test_repository_standard.py`.

## Additional repository gates

```bash
python scripts/check_intersections.py
```


## Repository-standard test

`tests/test_repository_standard.py` reads real tracked files and verifies the
required standard surfaces, manuscript section contract (no unresolved
placeholders), version consistency across manifests/citation/changelog, and
README/CI/docs presence. Run it with:

```bash
python -m pytest --noconftest tests/test_repository_standard.py -q
```

CI in `.github/workflows/` invokes this test in a `compliance` job alongside
version, manuscript, and API-doc checks.
