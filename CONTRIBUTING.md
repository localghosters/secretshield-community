# Contributing

SecretShield Community Edition is a small, community-maintained foundation.
Contributions are welcome when they improve core reliability, clarify an
existing limitation, or add a carefully scoped detector. This edition is
intentionally less comprehensive than the primary SecretShield project; see
[ROADMAP.md](ROADMAP.md) before proposing a large workflow or integration.

## Development setup

Follow [BUILDING.md](BUILDING.md) to create a Python 3.10+ environment, then
install the development extra:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
```

The repository's GitHub Actions workflow runs the test suite and builds the
Python package. It does not generate CI workflows for user projects.

## Pull requests

1. Create a focused branch from `main`.
2. Keep built-in detection and redaction behavior reliable; never add a
   deliberate false negative, silent fallback, or misleading success result.
3. Add focused tests and update user documentation for behavior changes.
4. Use only fake credentials in source, tests, and examples.
5. Describe compatibility impacts and any Community Edition scope boundary.

New detection patterns should include fake positive and negative examples.
Proposals should document what the pattern detects, its known blind spots, and
how false positives are controlled. See the detector coverage task in
[ROADMAP.md](ROADMAP.md).

## Bugs and feature proposals

Search existing issues before opening a new one. Bug reports should include
the operating system, Python version, reproduction steps, and expected versus
actual behavior. Remove credentials and private information from logs.

- [Report a bug or propose a change](https://github.com/secretshield-ce/secretshield-community/issues)
- [Build and test the project](BUILDING.md)
- [Community Edition scope and roadmap](ROADMAP.md)

The MIT license is unchanged. Do not copy or port implementation code from
separately licensed SecretShield versions.
