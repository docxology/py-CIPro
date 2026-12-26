# Changelog

All notable changes to `py-CIPro` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Committed `uv.lock` for reproducible dependency resolution and switched CI to `uv sync --locked` (with cache) across the Python 3.11-3.14 matrix.
- Added `.python-version` (3.14) and used it for the compliance job setup.

## [0.9.3] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
