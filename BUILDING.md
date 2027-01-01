# Building SecretShield Community Edition

SecretShield Community Edition is built from this repository's source. This
project does not distribute prebuilt standalone executables, and these
instructions do not install the published PyPI release. You build the Python
package yourself, then install the wheel generated in your local `dist/`
directory.

The project supports Python 3.10 and newer. Its only runtime dependency is
`tomli` on Python 3.10; Python 3.11+ uses the standard library.

## 1. Clone the repository

```bash
git clone https://github.com/localghosters/secretshield-community.git
cd secretshield-community
```

## 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use the Python executable in the environment
directly (`.\.venv\Scripts\python.exe`) or follow your organization's policy
for script execution. Do not change system-wide policy just for this project.

**Linux/macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install build and development dependencies

```bash
python -m pip install --upgrade pip
python -m pip install build
python -m pip install -e ".[dev]"
```

`build` creates standard Python distribution archives. The `dev` extra installs
the project's test runner (`pytest`). The editable install uses the checked-out
source tree for development; it does not fetch or install a published package.

## 4. Build the Python distribution

From the repository root, run:

```bash
python -m build
```

The generated `dist/` directory contains a wheel (`.whl`) and a source
distribution (`.tar.gz`). These are your local build outputs; neither file is
downloaded from this repository or published automatically.

## 5. Install your locally generated wheel

Use the wheel filename shown in `dist/`:

```bash
python -m pip install dist/<generated-wheel-file>.whl
```

Replace `<generated-wheel-file>` with the actual wheel filename, for example
the `secretshield-...-py3-none-any.whl` produced by your build. This installs
the package you just built from this checkout, not the published PyPI release.
The `secretshield` package name is retained for compatibility with the
project's existing imports and commands.

## 6. Run and test it

Verify the version and available command-line interface:

```bash
secretshield --version
ss --version
secretshield --help
secretshield scan .
```

`secretshield` and `ss` are console-script entry points declared in
`pyproject.toml`. To use the package from Python, import `secretshield`.
To initialize project configuration and a Git hook, run `secretshield init`
from the project you want to configure.

Run the test suite from the repository root:

```bash
python -m pytest -q
```

For ongoing development, keep the editable install active:
`python -m pip install -e ".[dev]"`. It makes commands use your working tree.

## 7. Optional standalone executable builds

Standalone builds are optional and are created locally with the repository's
existing PyInstaller packaging setup. This repository does not build, attach,
or publish executables in GitHub Actions; no executable downloads are provided
here.

In the activated virtual environment, install the pinned build tools and build
for the operating system and CPU architecture on which you are working:

```bash
python -m pip install -r standalone/requirements-build.txt
python standalone/build.py
```

The builder creates and smoke-tests a platform-specific executable package.
Raw PyInstaller output is placed in `dist/standalone/`; packaged local outputs
are placed in `dist/local-builds/`. Windows uses a folder-based build with
launchers; Linux and macOS use a single-file build. PyInstaller bundles the
Python runtime and SecretShield, but does not bundle Git or arbitrary
third-party modules used by scripts passed to `secretshield run`.

**Windows installer (optional):** build the standalone app first, install
Inno Setup 6 locally, then run this from PowerShell:

```powershell
.\standalone\windows\build-installer.ps1
```

It creates an installer in `dist/local-builds/`. The installer is generated
from your local build; it is not supplied by this repository. Windows
installer lifecycle checks are defined in `standalone/windows/test-installer.ps1`
and can only run on Windows.

Each build runs on the current platform and architecture. Cross-platform
executables should be built on their target platforms. Unsigned local
executables may prompt operating-system security warnings. Review and test
your own outputs before distributing them.
