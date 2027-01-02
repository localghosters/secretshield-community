# SecretShield Community Edition

**SecretShield, built by the community, for the community.**

Community Edition is a small, source-built foundation for local secret
detection. It scans text files, can inspect staged Git content, and provides
best-effort redaction for output and logging in a Python process. Its detector
set is useful but **not exhaustive**; it is not a replacement for a dedicated
history scanner, secret manager, or organization-wide security service.

This is not the primary SecretShield distribution. The Community Edition
intentionally omits several advanced workflows and convenience features. See
[ROADMAP.md](ROADMAP.md) for the scope boundary and contributor tasks.

## Get started

```bash
git clone https://github.com/secretshield-ce/secretshield-community.git
cd secretshield-community
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
ssc scan .
secretshield-community scan .
```

On Windows, use the PowerShell commands in [BUILDING.md](BUILDING.md). The
installable distribution is named `secretshield-community`; its Python import
package remains `secretshield`. The `secretshield-community` and `ssc`
commands invoke the same CLI. This distribution is not published to PyPI:
install it locally from the checkout with `python -m pip install .`. This
repository does not distribute prebuilt executables or installers.

## Supported foundation

- Local file/directory scanning with the current built-in credential patterns
  and a generic high-entropy heuristic.
- Text and JSON reports, baselines, command-line include/exclude filters, and
  a simple `.secretshieldignore` file.
- Git staged-content scanning and an optional local pre-commit hook.
- Python-process `stdout`, `stderr`, and standard logging redaction.
- Manually maintained, project-local regex rules.
- **Experimental:** narrowly scoped Python literal-assignment Auto-Fix.

This edition does not scan Git history, export SARIF, generate CI workflows,
provide provider-specific rotation guidance, or build standalone executables.
The scope reduction is intentional; removed features are listed in
[USAGE.md](USAGE.md).

## Development

Run the full test suite with `python -m pytest -q`. Contributions should keep
the current scanning and redaction behavior reliable and stay within the
Community Edition boundary. See [CONTRIBUTING.md](CONTRIBUTING.md).

Please use fake credentials in examples, tests, and reports. If a real
credential is exposed, revoke it with its provider immediately.

## License

MIT. See [LICENSE](LICENSE).
