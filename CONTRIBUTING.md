# Contributing to SecretShield Community Edition

SecretShield Community Edition is a community-driven project. Contributions
are welcome: fixes, tests, documentation improvements, new detection formats,
and thoughtful feature proposals all help make the project better.

## Development setup

Follow [BUILDING.md](BUILDING.md) to clone the repository and create a Python
3.10+ virtual environment. For a development install:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Run the full test suite before opening a pull request:

```bash
python -m pytest -q
```

The project uses the existing tests in `tests/`; add focused tests for behavior
your change introduces or fixes. CI also builds the Python distribution. It
does not build or publish standalone executables.

## Pull requests

1. Create a focused branch from `main`.
2. Make the smallest change that addresses the issue and keep existing
   SecretShield behavior intact unless the change explicitly intends otherwise.
3. Add or update tests and documentation where appropriate.
4. Run the tests and include the relevant results in your pull request.
5. Explain the problem, the approach, and any compatibility impact.

Please use fake credentials only in code, tests, examples, screenshots, and
issue reports. Never commit a real token, password, private key, or other
credential. If you discover an exposed credential, revoke it immediately and
report the incident without repeating the value.

## Bugs, features, and discussion

Search existing issues before opening a new one. For a bug report, include
your operating system, Python version, reproduction steps, and the expected
and actual behavior. Remove secrets and private information from logs and
examples. For a feature request, describe the use case and how the feature
should behave.

- [Report a bug or request a feature](https://github.com/localghosters/secretshield-community/issues)
- [Explore the community repository](https://github.com/localghosters/secretshield-community)
- [Build and test the project](BUILDING.md)
- [Read the usage guide](USAGE.md)

## Distribution model

This edition is built from source by contributors. The repository does not distribute
prebuilt standalone binaries or direct users to install the published PyPI
release. Python wheels, source archives, and optional standalone executables
can all be generated locally; see [BUILDING.md](BUILDING.md).
