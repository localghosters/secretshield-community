# SecretShield Community Edition

**SecretShield, built by the community, for the community.**

SecretShield helps developers prevent accidental credential exposure. It
redacts secrets from Python output and logs, scans source code and Git history,
can safely move clear-cut hardcoded assignments into `.env`, supports custom
detection rules and SARIF, and can guard commits with a Git hook.

This repository is the community-driven, self-buildable distribution. The
source is open for everyone to understand, build, use, change, and improve.
It is not the official SecretShield distribution: this repository does not
distribute or publish prebuilt standalone executables, and this edition is not installed
from the published PyPI package. Build and install your own copy from this
source.

## Build and install from source

The full cross-platform guide is in [BUILDING.md](BUILDING.md). In brief:

```bash
git clone https://github.com/localghosters/secretshield-community.git
cd secretshield-community
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install build
python -m pip install -e ".[dev]"
python -m build
```

The build creates a wheel and source archive in `dist/`. Install the wheel
created from your checkout (replace the placeholder with its actual filename):

```bash
python -m pip install dist/<generated-wheel-file>.whl
secretshield --version
secretshield scan .
```

On Windows, use the PowerShell activation commands in [BUILDING.md](BUILDING.md).
The wheel is built locally from this source; it is not downloaded from PyPI.
You can also build your own standalone executable locally with the existing
PyInstaller setup; see [Optional standalone builds](BUILDING.md#optional-standalone-builds).
Executables are not generated or distributed by this repository's GitHub Actions.

## Try it

```python
import secretshield

api_key = "sk-example1234567890abcdefFAKEKEY"
print("API key:", api_key)
```

```text
API key: ********
⚠ secretshield: Potential secret detected and redacted.
```

Scan a project or initialize its configuration and Git hook:

```bash
secretshield scan .
secretshield init
```

Every CLI command also works with the shorter `ss` alias. For installation,
configuration, CLI options, and limitations, see the [usage guide](USAGE.md).

## What it does

| Capability | Description |
|---|---|
| Runtime protection | `import secretshield` redacts secrets from this Python process's `stdout`, `stderr`, and standard logging |
| Static scanning | Finds hardcoded credentials across common source, configuration, and text formats |
| Auto-Fix | Offers to move unambiguous Python and JavaScript/TypeScript assignments into `.env` |
| Rotation assistant | Guides credential revocation, replacement, and leftover checks; it never revokes credentials itself |
| Git integration | Scans staged changes, Git history, and can install a pre-commit hook |
| Custom rules | Extend detection with `.secretshield-rules.toml` |
| SARIF | Export findings in SARIF 2.1.0 for code-scanning integrations |
| GitHub Actions | Generate a workflow that builds/installs this edition from its source repository and scans your project |

SecretShield runs locally and makes no telemetry or network calls during
scanning. GitHub Actions integrations naturally use GitHub to check out source
and report results.

## Community development

The project is open to contributions of all sizes: bug fixes, detector
improvements, documentation, tests, and ideas. See
[CONTRIBUTING.md](CONTRIBUTING.md) to set up a development environment, run
checks, report a bug, request a feature, or open a pull request.

- [Build from source](BUILDING.md)
- [Usage guide](USAGE.md)
- [GitHub Actions guide](GITHUB-ACTIONS.md)
- [Report a bug or request a feature](https://github.com/localghosters/secretshield-community/issues)
- [Browse discussions and contribute](https://github.com/localghosters/secretshield-community)

Please use fake credentials in examples, tests, and issue reports. If a real
credential is exposed, revoke it with its provider immediately.

## License

MIT. See [LICENSE](LICENSE).
