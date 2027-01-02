# SecretShield Community Edition — Usage

Community Edition is intentionally limited to local scanning and Python-process
output redaction. Its installable distribution is named
`secretshield-community`; its Python import package remains `secretshield`.
Both the `secretshield-community` and `ssc` commands invoke the same CLI and
support the same retained commands and options. Its current built-in detector
list is **not exhaustive**;
findings are heuristic and can include false positives or miss unusual
credential formats.

## Install

Build and install from source as described in [BUILDING.md](BUILDING.md). This
package is not published to PyPI; install it from a local checkout or a locally
built wheel.

```bash
ssc --help
secretshield-community --help
```

## Scan a project

```bash
ssc scan .
ssc scan ./src
ssc scan app.py --json
ssc scan . --format json --output findings.json
ssc scan . --staged
secretshield-community scan . --fix
```

`scan` reads the current contents of a file or directory. It does not execute
files. `--staged` reads the Git index, so it checks what the next commit would
contain, including partially staged files. Text is the default report; JSON
contains paths, line numbers, detector kinds, and a count, never matched secret
values. Exit status is `0` for no findings, `1` when findings exist, and `2`
for a scanner or report-writing error.

Available scan options:

| Option | Effect |
|---|---|
| `--entropy-threshold FLOAT` | Adjust the generic high-entropy heuristic (default `4.2`). |
| `--json` or `--format json` | Write machine-readable JSON. |
| `--output FILE` | Write a JSON report to a file; use with `--json` or `--format json`. |
| `--include PATTERN` | Restrict scanning to matching filenames or relative paths; repeatable. |
| `--exclude PATTERN` | Skip matching paths; repeatable and takes precedence over `--include`. |
| `--no-ignore` | Include default-skipped directories and SecretShield metadata files. |
| `--no-inline-ignore` | Report findings on lines with a `secretshield:ignore` marker. |
| `--staged` | Scan Git-staged content instead of the path argument. |
| `--baseline` | Write or refresh `.secretshield-baseline.json` from current findings. |
| `--fix` | Run the experimental Python-only Auto-Fix described below. |

The simple `.secretshieldignore` file accepts one glob per line; blank lines
and lines beginning with `#` are ignored. A trailing `/` excludes that
directory and its contents. Use `--exclude` for one-off filters. There is no
`secretshield.toml` project configuration; an older file with that name is
not read as configuration and may be scanned as ordinary TOML content.

SecretShield skips common dependency/build directories by default, including
`.git`, `node_modules`, virtual environments, `dist`, and `build`. The scanner
accepts common source, configuration, and text formats as plain text; the
detectors are not language-specific.

## Inline ignore comments

Use an inline marker only for a finding you have reviewed and intentionally
accepted:

```python
token = "reviewed-placeholder"  # secretshield:ignore
token = "reviewed-placeholder"  # secretshield:ignore[github_token]
# secretshield:ignore-next-line[github_token]
token = "reviewed-placeholder"
```

`secretshield:ignore` applies to findings starting on the same line;
`secretshield:ignore-next-line` applies to the following line. Optional
`[kind, kind]` filters the marker to specific detector names. Use
`--no-inline-ignore` to audit findings normally suppressed by these markers.
JSON reports include an `inline_ignored` count when findings are suppressed.

## Git hook

```bash
ssc install-hook
ssc uninstall-hook
```

The optional local pre-commit hook scans staged files. It requires the
`secretshield-community` command to be on `PATH` when committing and preserves
an existing hook when it can wrap it. The hook invokes `scan-staged`; Git
integration is local only.

## Custom rules

Write `.secretshield-rules.toml` by hand to add a simple project-local regular
expression:

```toml
[[rules]]
name = "Internal API key"
pattern = "MYAPP_[A-Za-z0-9]{32}"
```

Rules have only a `name` and `pattern`; they add detectors but cannot disable
built-in patterns. Validate the file with:

```bash
ssc rules check
```

There are no rule creation, listing, or interactive test commands. A malformed
rule is reported by `rules check`; valid rules in the same file remain usable.
Use fake samples when testing rules.

## Python runtime redaction

Importing `secretshield` enables heuristic redaction for this Python process's
`stdout`, `stderr`, and standard logging:

```python
import secretshield

print("token:", token)
```

Use `secretshield.enable()` / `disable()` to control the wrappers, or
`secretshield-community run script.py` to run a Python script with protection
enabled.
`detect(text)` returns detector matches and `redact(text)` returns redacted
text plus a boolean. Runtime protection does not inspect files, network
traffic, screenshots, or other processes; it is best-effort defense in depth,
not the only secret-control mechanism.

## Experimental Python Auto-Fix

`ssc scan . --fix` can offer to move a **single, unambiguous Python
string-literal assignment** into `.env`. It requires an interactive terminal,
asks before changing a file, and leaves uncertain cases untouched. It does not
rewrite JavaScript, TypeScript, JSX, TSX, or other languages. Review every
change and verify that `.env` is protected before using this experimental
helper. It is not a general remediation or refactoring tool.

## Detection coverage

The current built-in set includes:

`aws_access_key_id`, `aws_secret_access_key`, `github_token`,
`openai_api_key`, `anthropic_api_key`, `slack_token`, `stripe_key`,
`google_api_key`, `gitlab_token`, `npm_token`, `pypi_token`,
`sendgrid_api_key`, `huggingface_token`, `slack_webhook_url`,
`discord_webhook_url`, `jwt`, `bearer_token`, `private_key_block`,
`generic_labeled_secret`, and `high_entropy`.

Known-format patterns are combined with a high-entropy heuristic. Detection is
not exhaustive or a guarantee that a repository is clean. New formats should
be proposed with positive and negative test cases; see [ROADMAP.md](ROADMAP.md).

## Community Edition removals and non-goals

The following features are not part of this edition:

- Git history and diff scans (`--history`, `--max-commits`, and `--diff`).
  Community Edition scans the current tree or staged index only. It cannot
  determine whether a secret was committed previously.
- SARIF output and GitHub Code Scanning upload workflows.
- Generated GitHub Actions workflows; use your own CI configuration if
  desired.
- Provider-specific rotation guidance, provider API access, revocation, or
  verification.
- `secretshield.toml`, the interactive `init` wizard, and file-opening or
  file-creation convenience switches.
- Interactive custom-rule authoring/testing/listing and JavaScript/TypeScript
  Auto-Fix.
- Standalone executables, installers, and managed updates; Community Edition
  does not provide standalone executables.
- The `ss` command and creator/browser-help flags.

These are intentional scope reductions, not hidden or silently disabled
security checks. Unsupported commands and options are rejected by the CLI.
For categories intentionally reserved outside Community Edition, see the
[scope roadmap](ROADMAP.md).

## Safer use

Revoke a real exposed credential with its provider. Community Edition does not
revoke credentials and does not scan Git history. Treat the scanner and
runtime redaction as defense in depth alongside least privilege, secret
managers, and any dedicated repository-history scanning your project requires.
