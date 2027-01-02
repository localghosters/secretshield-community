"""Removed features must fail clearly; core scanning remains available."""

from __future__ import annotations

import pytest

from secretshield.cli import main


@pytest.mark.parametrize(
    "argv",
    [
        ["scan", ".", "--history"],
        ["scan", ".", "--diff", "HEAD"],
        ["scan", ".", "--rotate"],
        ["scan", ".", "--format", "sarif"],
        ["github-action"],
        ["init"],
        ["rules"],
        ["rule", "create"],
        ["--usage"],
        ["--ignore-file"],
        ["--creator"],
    ],
)
def test_removed_cli_surfaces_are_rejected(argv, capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(argv)

    assert exc_info.value.code == 2
    assert "error:" in capsys.readouterr().err


def test_old_project_toml_is_scanned_as_content_not_silently_ignored(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "secretshield.toml").write_text(
        'api_key = "AKIAABCDEFGHIJKLMNOP"\n', encoding="utf-8"
    )

    assert main(["scan", "."]) == 1
