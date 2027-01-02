# Building SecretShield Community Edition

Community Edition is an ordinary Python package built from this repository.
It supports Python 3.10 and newer. Its distribution is named
`secretshield-community`, while its Python import package remains
`secretshield`. The `secretshield-community` and `ssc` console commands point
to the same CLI. This project does not publish binaries, installers, or a
PyPI release.

## Install for development

Linux/macOS:

```bash
git clone https://github.com/secretshield-ce/secretshield-community.git
cd secretshield-community
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Windows PowerShell:

```powershell
git clone https://github.com/secretshield-ce/secretshield-community.git
cd secretshield-community
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

The editable install uses the checked-out source. Run:

```bash
secretshield-community --version
ssc --version
ssc scan .
secretshield-community scan . --fix
python -m pytest -q
```

## Build a Python distribution locally

Install the build frontend and create the wheel and source archive:

```bash
python -m pip install build
python -m build
```

The outputs are written to `dist/`. Install a wheel from that directory using
its generated filename:

```bash
python -m pip install dist/<generated-wheel-file>.whl
```

The wheel is built from your checkout, not downloaded from PyPI. Since this
distribution is not published, `pip install secretshield-community` from the
package index is not supported. Community Edition does not include standalone
executable or installer build tooling.

For testing and contribution guidance, see [CONTRIBUTING.md](CONTRIBUTING.md).
