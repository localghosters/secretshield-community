# GitHub Actions with SecretShield Community Edition

SecretShield can generate a GitHub Actions workflow for scanning a project on
pushes and pull requests. The generated workflow checks out the
SecretShield Community Edition source repository and installs the package from
that source checkout. It does not install the published PyPI package or
download a prebuilt executable.

First, build and install this repository locally as described in
[BUILDING.md](BUILDING.md), then run the CLI from the repository you want to
configure:

```bash
secretshield github-action
```

Use `--sarif` to also upload SARIF findings to GitHub Code Scanning:

```bash
secretshield github-action --sarif
```

The command writes `.github/workflows/secretshield.yml` and leaves an existing
workflow untouched unless `--force` is specified. The workflow checks out
your project and the community source, installs the locally built Python
package from source in the runner, and runs `secretshield scan .`.

The SARIF variant additionally requests `security-events: write` and uploads
the report to GitHub Code Scanning. GitHub may require Code Security for
private repositories, and uploads from fork pull requests may not have write
permission.

To see and edit the exact generated YAML, run `secretshield github-action` in a
test directory. Review the workflow before committing it, especially its
permissions and source repository/ref. For complete CLI details, see the
[GitHub Actions section of the usage guide](USAGE.md#github-actions).
