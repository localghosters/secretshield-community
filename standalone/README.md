# Building standalone executables locally

This directory contains the optional PyInstaller packaging for SecretShield
Community Edition. It does not contain prebuilt executables. The source,
build scripts, and installer tooling are provided so contributors can inspect,
modify, and build their own copies.

| File | Purpose |
|---|---|
| `version.py` | Reads the version from the package and verifies it agrees with `pyproject.toml`. |
| `entry.py` | Prepares streams for the frozen executable and calls the existing CLI entry point. |
| `secretshield.spec` | PyInstaller spec; Windows uses a shared onedir runtime, Linux/macOS use onefile by default. |
| `build.py` | Checks the build environment, invokes PyInstaller, smoke-tests the executable, and packages local outputs. |
| `requirements-build.txt` | Pinned, build-only packaging tools. |
| `windows/secretshield.iss` | Inno Setup definition for a locally generated Windows installer. |
| `windows/build-installer.ps1` | Compiles the installer from a local standalone build. |
| `windows/test-installer.ps1` | Windows installer lifecycle test. |
| `windows/assets/` | Installer artwork and its optional asset-generation helper. |

## Build on the current platform

From the repository root, activate a virtual environment, install the source
package and pinned build dependencies, and run:

```bash
python -m pip install -e .
python -m pip install -r standalone/requirements-build.txt
python standalone/build.py
```

The builder writes raw PyInstaller output to `dist/standalone/` and packaged
local outputs to `dist/local-builds/`. It builds for the current operating
system and architecture; build separately on each target platform. Windows
uses an onedir layout, while Linux and macOS use onefile by default. See
[BUILDING.md](../BUILDING.md) for the complete Python package build and install
guide.

On Windows, install Inno Setup 6 and run:

```powershell
.\standalone\windows\build-installer.ps1
```

This creates an installer from your locally built files. The repository does
not upload or distribute that installer or any other standalone executable.
The installer test requires Windows and is run locally with:

```powershell
.\standalone\windows\test-installer.ps1
```

PyInstaller includes the Python runtime and SecretShield, not Git or arbitrary
third-party dependencies used by scripts passed to `secretshield run`.
Unsigned locally generated executables may trigger operating-system warnings.
Review the packaging code and your local outputs before distributing anything.
