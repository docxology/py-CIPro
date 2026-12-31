"""Repository-standard conformance tests.

These tests read real tracked files (no mocks, no network) and enforce the
docxology public-repository standard surfaces: required documentation,
manuscript file contracts, version consistency, and API/verification surfaces.
"""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "CITATION.cff",
    "CHANGELOG.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "pyproject.toml",
    "docs/README.md",
    "docs/documentation-index.md",
    "docs/repository-standard.md",
    "docs/verification.md",
    "docs/manuscript/README.md",
    "docs/manuscript/config.yaml",
    "docs/manuscript/references.bib",
    "docs/api/README.md",
)

PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")
VERSION = re.compile(
    r"^(?:\d{4}\.\d{1,2}\.\d{1,2}(?:\.\d+)?|\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?)$"
)


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def _manuscript_files(config_text: str) -> list[str]:
    files: list[str] = []
    in_files = False
    for line in config_text.splitlines():
        if re.match(r"^files:\s*$", line):
            in_files = True
            continue
        if in_files:
            if line.startswith((" ", "\t", "-")):
                match = re.match(r"^\s*-\s*[\"']?([^\"'\s#]+)[\"']?", line)
                if match:
                    files.append(match.group(1))
                continue
            if line.strip() and not line.lstrip().startswith("#"):
                break
    return files


def _paper_version(config_text: str) -> str | None:
    in_paper = False
    for line in config_text.splitlines():
        if re.match(r"^paper:\s*$", line):
            in_paper = True
            continue
        if in_paper:
            if line and not line.startswith((" ", "\t")):
                break
            match = re.match(r"^\s+version:\s*[\"']?([^\"'\s#]+)", line)
            if match:
                return match.group(1)
    return None


def test_required_files_exist() -> None:
    missing = [
        rel
        for rel in REQUIRED_FILES
        if not (ROOT / rel).is_file() or (ROOT / rel).stat().st_size == 0
    ]
    assert not missing, f"missing required standard files: {missing}"


def test_docs_layout_and_guides() -> None:
    for rel in (
        "docs",
        "docs/manuscript",
        "docs/api",
        "docs/guides",
        "tests",
        ".github/workflows",
    ):
        assert (ROOT / rel).is_dir(), rel
    guides = sorted((ROOT / "docs/guides").glob("*.md"))
    assert len(guides) >= 2, guides


def test_readme_mentions_standard_surfaces() -> None:
    text = _read("README.md").lower()
    for token in ("docs/", "test", "license", "citation"):
        assert token in text, f"README does not mention {token!r}"


def test_manuscript_contract() -> None:
    config = _read("docs/manuscript/config.yaml")
    assert "paper:" in config
    assert "title:" in config
    assert _paper_version(config), (
        "paper.version missing from docs/manuscript/config.yaml"
    )
    files = _manuscript_files(config)
    assert files, "config.yaml files list is empty"
    base = ROOT / "docs" / "manuscript"
    for name in files:
        path = (base / name).resolve()
        assert path.is_relative_to(base.resolve()), (
            f"section escapes manuscript dir: {name}"
        )
        assert path.is_file(), f"missing section: {name}"
        assert path.stat().st_size > 0, f"empty section: {name}"
        text = path.read_text(encoding="utf-8")
        assert not PLACEHOLDER.search(text), f"unresolved placeholder in {name}"


def test_version_consistency() -> None:
    project = tomllib.loads(_read("pyproject.toml")).get("project", {})
    version = project.get("version")
    assert isinstance(version, str), version
    assert VERSION.match(version), version
    citation = re.search(
        r'^version:\s*["\']?([^"\'\s#]+)', _read("CITATION.cff"), re.MULTILINE
    )
    assert citation is not None, "CITATION.cff version missing"
    assert citation.group(1) == version, f"CITATION.cff version != {version}"
    changelog = _read("CHANGELOG.md")
    headings = [
        m.group(1)
        for m in re.finditer(r"^##\s+\[?([^\]\s]+)\]?", changelog, re.MULTILINE)
    ]
    released = [h for h in headings if h.lower() != "unreleased"]
    assert released, "CHANGELOG has no released version heading"
    assert released[0] == version, (
        f"newest CHANGELOG heading {released[:1]} != {version}"
    )
    config = _read("docs/manuscript/config.yaml")
    assert _paper_version(config) == version, "manuscript version != package version"
    for filename in ("codemeta.json", ".zenodo.json"):
        assert json.loads(_read(filename))["version"] == version, filename
    package_json = ROOT / "package.json"
    if package_json.is_file():
        assert (
            json.loads(package_json.read_text(encoding="utf-8")).get("version")
            == version
        )
    cargo = ROOT / "Cargo.toml"
    if cargo.is_file():
        match = re.search(
            r'^version\s*=\s*"([^"]+)"', cargo.read_text(encoding="utf-8"), re.MULTILINE
        )
        assert match is not None, "Cargo workspace version missing"
        assert match.group(1) == version, "Cargo workspace version != package version"


def test_resolved_figures_use_tracked_assets() -> None:
    base = ROOT / "docs" / "manuscript"
    figures = set()
    for name in _manuscript_files(_read("docs/manuscript/config.yaml")):
        section = base / name
        for target in re.findall(r"^!\[.*?\]\(([^)]+)\)", section.read_text(encoding="utf-8"), re.M):
            asset = (section.parent / target).resolve()
            assert asset.parent == base / "figures" and asset.is_file(), (name, target)
            figures.add(asset)
    assert figures == set((base / "figures").glob("*.png"))


def test_publication_metadata() -> None:
    import runpy

    import pytest
    import yaml

    metadata = runpy.run_path(str(ROOT / "scripts" / "manuscript_publication.py"))
    publication_record = metadata["publication_record"]
    repository = metadata["REPOSITORY"]

    version = tomllib.loads(_read("pyproject.toml"))["project"]["version"]
    config = yaml.safe_load(_read("docs/manuscript/config.yaml"))
    citation = yaml.safe_load(_read("CITATION.cff"))
    zenodo = json.loads(_read(".zenodo.json"))
    variables = {"PACKAGE_VERSION": version, "GITHUB_SOURCE_URL": repository + "/tree/1d3dcf4bb2954a66ca005af2f8e2e96e6cff1196"}
    record = publication_record(variables, config, citation, zenodo)
    archived = next(item for item in citation["references"] if item.get("version") == "0.9.3")
    assert archived["doi"] == "10.5281/zenodo.24352380"
    assert archived["url"] == repository + "/releases/tag/v0.9.3"
    if config["publication"]["release_status"] == "unreleased":
        assert record == {"release_status": "unreleased", "source_url": variables["GITHUB_SOURCE_URL"]}
        with pytest.raises(ValueError, match="release DOI"):
            publication_record(variables, config, dict(citation, doi=archived["doi"]), zenodo)
        for stale in ({"doi": archived["doi"]}, {"publication_date": "2026-11-18"}):
            with pytest.raises(ValueError, match="Zenodo"):
                publication_record(variables, config, citation, {**zenodo, **stale})
    with pytest.raises(ValueError, match="Zenodo"):
        publication_record(variables, config, citation, dict(zenodo, related_identifiers=[]))

    # Replay the historical release contract without assigning its DOI to development.
    released = {"paper": {"version": archived["version"]}, "publication": {"doi": archived["doi"]}}
    deposit = {"version": archived["version"], "related_identifiers": [{"identifier": archived["url"]}]}
    package = {"PACKAGE_VERSION": archived["version"]}
    result = publication_record(package, released, archived, deposit)
    assert result["github_release"] == archived["url"]
    assert result["doi_url"] == "https://doi.org/" + archived["doi"]
    undated = dict(archived)
    del undated["date-released"]
    with pytest.raises(ValueError, match="release date"):
        publication_record(package, released, undated, deposit)
    conflicting = dict(released, publication=dict(released["publication"], intended_version="0.9.2"))
    with pytest.raises(ValueError, match="intended"):
        publication_record(package, conflicting, archived, deposit)
    with pytest.raises(ValueError, match="DOIs"):
        publication_record(package, released, dict(archived, doi=""), deposit)


def test_offline_manifest_identifies_snapshot(tmp_path: Path) -> None:
    import runpy

    renderer = runpy.run_path(str(ROOT / "scripts" / "render_manuscript.py"))
    manifest = renderer["render"](ROOT, tmp_path)
    assert manifest["snapshot_version"] == "0.9.3"
    project = tomllib.loads(_read("pyproject.toml"))["project"]
    assert manifest["version"] == project["version"]


def test_api_and_verification_surfaces() -> None:
    assert (ROOT / "docs/api/README.md").read_text(encoding="utf-8").strip()
    assert (ROOT / "docs/verification.md").read_text(encoding="utf-8").strip()
    workflow_dir = ROOT / ".github/workflows"
    workflows = list(workflow_dir.glob("*.yml")) + list(workflow_dir.glob("*.yaml"))
    assert workflows, "no CI workflow"
    assert any("test" in p.read_text(encoding="utf-8").lower() for p in workflows)
