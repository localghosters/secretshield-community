"""Packaging and documentation must match the supported Community Edition."""

from __future__ import annotations

import subprocess
import sysconfig
from importlib.metadata import distribution
from pathlib import Path

import secretshield
import pytest

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10
    import tomli as tomllib

ROOT = Path(__file__).resolve().parent.parent


def test_python_package_metadata_has_one_cli_and_matching_version():
    with (ROOT / "pyproject.toml").open("rb") as file:
        project = tomllib.load(file)["project"]

    assert project["version"] == secretshield.__version__
    assert project["name"] == "secretshield-community"
    assert project["scripts"] == {
        "secretshield-community": "secretshield.cli:main",
        "ssc": "secretshield.cli:main",
    }
    assert "ss" not in project["scripts"]
    installed = distribution("secretshield-community")
    assert installed.version == project["version"]
    installed_scripts = {
        entry_point.name: entry_point.value
        for entry_point in installed.entry_points
        if entry_point.group == "console_scripts"
    }
    assert installed_scripts == project["scripts"]


def test_project_urls_use_the_canonical_repository():
    with (ROOT / "pyproject.toml").open("rb") as file:
        urls = tomllib.load(file)["project"]["urls"]

    canonical = "https://github.com/secretshield-ce/secretshield-community"
    assert urls["Homepage"] == canonical
    assert urls["Repository"] == canonical
    assert urls["Issues"] == f"{canonical}/issues"


def test_repository_text_has_no_legacy_owner_links():
    legacy_owner = "localghosters" + "/secretshield-community"
    text_extensions = {
        ".cfg",
        ".ini",
        ".json",
        ".md",
        ".py",
        ".rst",
        ".toml",
        ".txt",
        ".yaml",
        ".yml",
    }

    stale_files = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in text_extensions:
            continue
        if legacy_owner in path.read_text(encoding="utf-8", errors="replace"):
            stale_files.append(path.relative_to(ROOT).as_posix())

    assert stale_files == []


def _installed_command(name):
    scripts = Path(sysconfig.get_path("scripts"))
    candidates = [scripts / name, scripts / f"{name}.exe"]
    return next((path for path in candidates if path.exists()), None)


@pytest.mark.parametrize("command", ["ssc", "secretshield-community"])
def test_installed_commands_share_help_scan_and_fix_behavior(command, tmp_path):
    executable = _installed_command(command)
    if executable is None:
        pytest.skip("console entry points are not installed in this environment")

    help_result = subprocess.run(
        [str(executable), "--help"], capture_output=True, text=True, check=False
    )
    assert help_result.returncode == 0
    assert "usage: secretshield-community" in help_result.stdout
    scan_help = subprocess.run(
        [str(executable), "scan", "--help"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert scan_help.returncode == 0
    assert "--fix" in scan_help.stdout
    version = subprocess.run(
        [str(executable), "--version"], capture_output=True, text=True, check=False
    )
    assert version.returncode == 0
    assert version.stdout.strip() == f"secretshield-community {secretshield.__version__}"

    clean = subprocess.run(
        [str(executable), "scan", "."],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert clean.returncode == 0

    source = tmp_path / "app.py"
    original = 'API_KEY = "AKIAABCDEFGHIJKLMNOP"\n'
    source.write_text(original, encoding="utf-8")
    fix = subprocess.run(
        [str(executable), "scan", ".", "--fix"],
        cwd=tmp_path,
        input="",
        capture_output=True,
        text=True,
        check=False,
    )
    assert fix.returncode == 1
    assert source.read_text(encoding="utf-8") == original
    assert not (tmp_path / ".env").exists()


def test_community_ci_tests_and_builds_the_python_package_only():
    workflow = (ROOT / ".github" / "workflows" / "tests.yml").read_text(encoding="utf-8")
    assert "python -m pytest -q" in workflow
    assert "python -m build" in workflow
    assert "secretshield-community --version" in workflow
    assert "ssc --version" in workflow
    assert "ss --version" not in workflow
    for runner in ("ubuntu-latest", "windows-latest", "macos-latest"):
        assert runner in workflow
    assert "standalone" not in workflow.lower()
    assert "upload-artifact" not in workflow


def test_git_hook_uses_the_canonical_community_command():
    hook = (ROOT / "secretshield" / "git" / "hooks.py").read_text(encoding="utf-8")
    assert "secretshield-community scan-staged" in hook
    assert "secretshield scan-staged" not in hook


def test_readme_sets_source_built_community_scope():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "# SecretShield Community Edition" in readme
    assert "built by the community" in readme
    assert "ROADMAP.md" in readme
    assert "python -m pip install ." in readme
    assert "`secretshield-community` and `ssc`" in readme
    assert "not published to PyPI" in readme
    assert "MIT" in readme


def test_usage_documents_removed_and_limited_features():
    usage = (ROOT / "USAGE.md").read_text(encoding="utf-8").lower()
    for boundary in (
        "does not scan git history",
        "sarif output and github code scanning",
        "generated github actions workflows",
        "does not provide standalone executables",
        "experimental",
        "python-only",
        "secretshield.toml",
        "ssc scan ./src",
        "secretshield-community scan . --fix",
        "same cli",
        "not published to pypi",
    ):
        assert boundary in usage


def test_build_and_contributor_guides_only_describe_supported_workflows():
    build = (ROOT / "BUILDING.md").read_text(encoding="utf-8").lower()
    contributing = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8").lower()
    assert "python -m build" in build
    assert "python -m pytest -q" in contributing
    assert "secretshield-community" in build
    assert "ssc" in build
    assert "standalone/" not in build
    assert "not published" in build


def test_source_distribution_manifest_includes_community_guides():
    manifest = (ROOT / "MANIFEST.in").read_text(encoding="utf-8").splitlines()
    for path in (
        "README.md",
        "USAGE.md",
        "BUILDING.md",
        "CONTRIBUTING.md",
        "ROADMAP.md",
        ".github/workflows/tests.yml",
    ):
        assert f"include {path}" in manifest


def test_roadmap_has_scope_categories_and_contributor_tasks():
    roadmap = (ROOT / "ROADMAP.md").read_text(encoding="utf-8").lower()
    for classification in ("core", "limited", "experimental", "not included"):
        assert classification in roadmap
    for task in ("detector coverage", "runtime redaction", "hook portability"):
        assert task in roadmap


def test_license_remains_mit():
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "MIT License" in license_text
    assert "Permission is hereby granted" in license_text
