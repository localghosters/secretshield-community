"""URL handling must not weaken generic or known-format secret detection."""

from __future__ import annotations

from secretshield.detector import _mask_url_identifiers, detect

DOC_URL = "https://github.com/secretshield-ce/secretshield-community/blob/main/USAGE.md"
FAKE_HIGH_ENTROPY = "aB3dE5gH7jK9mN1pQ3sT5vX7zA9cE1"
FAKE_AWS_KEY = "AKIAABCDEFGHIJKLMNOP"


def test_documentation_urls_are_not_high_entropy_findings():
    assert detect(f"Read {DOC_URL} for details.") == []


def test_url_masking_preserves_length_and_secret_offsets():
    text = f"before {DOC_URL} after {FAKE_HIGH_ENTROPY}"
    masked = _mask_url_identifiers(text)
    assert len(masked) == len(text)
    matches = detect(text)
    assert len(matches) == 1
    assert text[matches[0].start : matches[0].end] == FAKE_HIGH_ENTROPY


def test_credentials_and_query_values_inside_urls_are_still_detected():
    text = f"https://user:{FAKE_HIGH_ENTROPY}@host.example/path?k={FAKE_HIGH_ENTROPY}"
    assert [match.kind for match in detect(text)].count("high_entropy") >= 1


def test_known_format_detection_still_checks_urls():
    assert "aws_access_key_id" in {
        match.kind for match in detect(f"https://example.com/download/{FAKE_AWS_KEY}/file")
    }
