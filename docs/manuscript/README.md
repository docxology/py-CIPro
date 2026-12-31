# py-CIPro research manuscript

[Exact geometry of complete-intersection Calabi–Yau threefolds](00_abstract.md)
documents the software interface, pinned catalog, archive-wide calculations
and exact examples. The [publication and render guide](../manuscript.md)
explains how to hydrate and validate the current source using the pinned
Template runner.

- [Interface](01_interface.md) and [reproducibility](02_reproducibility.md)
- [Catalog](03_catalog.md) and [integral invariants](04_integral_invariants.md)
- [Methods](05_methods.md), [verification](06_verification.md), and
  [scholarship](07_scholarship.md)
- [Bibliography](references.bib), [configuration](config.yaml),
  [preamble](preamble.md), and [tracked figures](figures/)

The [versioned dashboard edition](../../src/py_cipro/research_data/manuscript.pdf)
is tied to its [original provenance record](../../src/py_cipro/research_data/provenance.json).

## Repository-standard render path

`docs/manuscript/config.yaml` lists the canonical ordered section `files` for the docxology public-repository standard. Validate and render an offline Markdown/HTML edition with `python scripts/render_manuscript.py --root . --validate-only` and `python scripts/render_manuscript.py --root . --formats md,html`; rendered output and `render_manifest.json` go to `output/manuscript/` and are regenerable.
The standard renderer reads a token-free [snapshot](resolved/06_verification.md)
of Python 0.9.3 at commit `1d3dcf4bb295`. Its package and Python requirements
describe that snapshot. For current development results, use the
[pinned build](../manuscript.md) to hydrate the numbered source sections
with the current revision and analysis evidence.

