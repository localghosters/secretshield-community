# Community Edition scope and roadmap

SecretShield Community Edition is a deliberately smaller, community-maintained
foundation. The primary SecretShield project is the more complete product;
Community Edition does not aim to match its breadth, convenience, integrations,
or automation. The boundary below is based on this repository's own scope and
does not assert unverified details about the primary project's implementation.

## Feature classification

| Status | Included capability | Boundary |
|---|---|---|
| **Core** | Local file/directory scanning with the current built-in formats and generic entropy heuristic | Scans checked-out content; detector coverage is finite and heuristic, not exhaustive. |
| **Core** | Text/JSON output, baselines, direct CLI include/exclude flags, `.secretshieldignore` | No rich project TOML configuration or report-format ecosystem. |
| **Core** | Python-process output/logging redaction and `detect()` / `redact()` APIs | Process-local and best-effort; not a file, network, or system-wide monitor. |
| **Limited** | Git staged scanning and a local pre-commit hook | No diff or history scan, hosted service, or SCM integration suite. |
| **Limited** | Project-local custom regex rules | Manual `[[rules]]` file with only `name` and `pattern`; validation only, not a policy language. |
| **Experimental** | Python-only assignment Auto-Fix | Opt-in; only clear single string-literal assignments; not a general refactoring or remediation system. |
| **Not included** | Rotation guidance, SARIF, generated Actions, standalone builds/installers, setup/rule wizards | Removed from the supported Community Edition surface to reduce secondary workflows and maintenance burden. |

## Removed from the supported surface

Community Edition intentionally does not offer:

- Git-history or diff scanning. It cannot identify secrets committed earlier
  and later deleted; use a dedicated history-scanning tool where needed.
- Provider-specific rotation workflows, automatic revocation, or verification.
- SARIF reports or generated GitHub Actions workflows.
- `secretshield.toml`, interactive project setup, interactive custom-rule
  management, the `ss` alias, and browser/creator/file-generation switches.
- JavaScript, TypeScript, JSX, or TSX source rewriting.
- Standalone executable and Windows installer build pipelines, published
  executables, or managed updates.

These exclusions keep the Community Edition narrower and less integrated
without making its supported workflows artificially difficult. Removed CLI
commands/options fail instead of appearing to work. The current detectors,
staged scan, and runtime redaction remain intact; the project does not create a
scope boundary by weakening those checks.

## Reserved boundary

Keep these categories outside the Community Edition roadmap unless the
maintainers explicitly revise the edition boundary: hosted or centralized
scanning, organization-wide policy and administration, provider API
revocation, broad SCM/IDE/CI integrations, non-Python runtime interception,
and managed executable distribution. These are reserved product-scope
categories, not claims that a particular capability exists in the primary
project today.

## Contributor tasks

These are issue-ready task proposals; no issue has been opened for them.

### Detector coverage fixtures

- Add fake positive and negative cases for every currently supported pattern.
- Require a provider/source reference and known limitations for new patterns.
- Keep false-positive behavior measurable; don't claim exhaustive coverage.

### Runtime redaction contract

- Document import-time stream/logging effects and explicit enable/disable.
- Test detector-error behavior and ensure output never implies successful
  redaction when a detection step fails.
- Preserve host-process behavior and never expose the detected value in
  diagnostics.

### Local hook portability

- Add integration coverage for hook install/uninstall and staged scanning on
  Linux, macOS, and Windows.
- Verify existing user hooks remain preserved and findings block commits.

### Custom-rule maintenance

- Add sanitized fixtures for manual regex rules and their validator.
- Document regex limitations without expanding into a general policy language.

### Migration note maintenance

- Keep the removal list and unsupported CLI behavior synchronized with the
  commands that remain in the parser.
- Add explicit migration guidance before any future compatibility break.

## Principles for future changes

1. Core scanning and redaction remain reliable; never add intentional
   vulnerabilities, weakened checks, or success-shaped failures.
2. Keep the supported feature set small. Prefer a focused fix or detector over
   a new automation framework or integration suite.
3. Label incomplete work **Experimental** and do not describe it as
   production-ready.
4. Do not copy or port implementation code from separately licensed
   SecretShield versions.
5. Keep the existing MIT license unchanged.
