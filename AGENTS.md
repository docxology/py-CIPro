# Working on py-CIPro

Use the [documentation index](docs/README.md) to find the supported Python
and Wolfram geometry domains. Follow the [documentation guide](docs/AGENTS.md)
for changes under `docs/` and the [manuscript guide](docs/manuscript/AGENTS.md)
when editing the manuscript.

Use an environment with the project dependencies installed and run the
offline checks from the repository root with the live-test opt-ins unset.

```sh
python -m unittest discover -s tests -v
```

The suite checks the bundled archive, exact geometry fixtures, source-to-catalog
coverage, the loopback dashboard API, and Python-to-WXF conversion. Use
`CIPro(backend="python")` for supported native calculations. The default
Wolfram backend, live kernel tests, and `py-cipro-qualify` require an activated
Wolfram Engine or Mathematica. Follow the [setup and test commands](README.md)
for kernel configuration and the live checks.

To reproduce the research manuscript, follow the [pinned manuscript build](docs/manuscript.md)
from a clean, committed checkout. Use its Template pin, replay commands, and
explicit hydration, render, and validation stages. The replay uses the bundled
release and runs without a Wolfram kernel. The build records the checkout's Git
commit. The published dashboard PDF and figures carry their own
[release provenance](src/py_cipro/research_data/provenance.json).
