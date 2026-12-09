"""Fixtures built from the module's own examples: every variant is the conforming example with one change."""

from pathlib import Path

import pytest

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.model import Finding, UseCase
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case

MODULE_ROOT = Path(__file__).resolve().parents[2]
CONFORMING_EXAMPLE = MODULE_ROOT / "examples" / "conforming" / "renew-a-library-loan.md"
NEAR_MISS_EXAMPLE = MODULE_ROOT / "examples" / "near-miss" / "renew-a-library-loan.md"
NEAR_MISS_FINDINGS = MODULE_ROOT / "examples" / "near-miss" / "expected-findings.yaml"

# The conforming example has no open question; tests that need one add this blocking question.
BLOCKING_QUESTION = (
    "### Q-1: Does Renew all ask the borrower to confirm before renewing?\n\n"
    "- **Affects:** A1, AC-5\n- **Settles it:** The member who requested this use case.\n"
)
ADD_A_BLOCKING_QUESTION = ("## Open Questions\n\nNone.\n", f"## Open Questions\n\n{BLOCKING_QUESTION}")


@pytest.fixture(scope="session")
def conforming_text() -> str:
    return CONFORMING_EXAMPLE.read_text(encoding="utf-8")


def changed(text: str, *replacements: tuple[str, str]) -> str:
    """The text with each `old` replaced by `new`; each `old` must occur exactly once, so a fixture cannot drift."""
    for old, new in replacements:
        assert text.count(old) == 1, f"expected exactly one {old!r}"
        text = text.replace(old, new)
    return text


def variant(text: str, *replacements: tuple[str, str]) -> UseCase:
    return parse_use_case(changed(text, *replacements))


def located(findings: list[Finding], check: CheckCode | None = None) -> list[tuple[str, str]]:
    return [(finding.check.value, finding.at) for finding in findings if check is None or finding.check is check]
