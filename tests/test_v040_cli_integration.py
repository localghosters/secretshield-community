"""Integration tests for baseline and staged-content scanning."""

from __future__ import annotations

import json
import subprocess

from secretshield.cli import main

FAKE_SECRET = "v040IntegrationFakeSecretABC123456"


def _init_repo(path):
    subprocess.run(["git", "init", "-q"], cwd=path, check=True)
    subprocess.run(["git", "config", "user.email", "t@t.com"], cwd=path, check=True)
    subprocess.run(["git", "config", "user.name", "T"], cwd=path, check=True)


def test_baseline_write_and_new_findings(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "app.py").write_text(f'API_KEY = "{FAKE_SECRET}"\n')
    assert main(["scan", ".", "--baseline"]) == 0
    assert (tmp_path / ".secretshield-baseline.json").exists()
    assert main(["scan", "."]) == 0

    (tmp_path / "new.py").write_text('TOKEN = "ghp_brandNewSecretNotInBaseline123456"\n')
    assert main(["scan", "."]) == 1


def test_staged_scan_reads_the_index_not_working_tree(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    _init_repo(tmp_path)
    (tmp_path / "a.py").write_text(f'API_KEY = "{FAKE_SECRET}"\n')
    subprocess.run(["git", "add", "a.py"], cwd=tmp_path, check=True)
    (tmp_path / "a.py").write_text("print('clean working tree content')\n")

    assert main(["scan", "--staged", "--json"]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert payload["secrets_found"] == 1


def test_staged_scan_outside_git_repo_fails(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert main(["scan", "--staged"]) == 2


def test_json_output_is_not_interleaved_with_progress(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "app.py").write_text(f'API_KEY = "{FAKE_SECRET}"\n')

    assert main(["scan", ".", "--json"]) == 1
    payload = json.loads(capsys.readouterr().out)
    assert payload["secrets_found"] == 1


def test_progress_is_silent_when_stderr_is_not_a_tty(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "app.py").write_text("print('clean')\n")

    assert main(["scan", "."]) == 0
    assert "Scanning..." not in capsys.readouterr().err
