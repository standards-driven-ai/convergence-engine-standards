"""Fixtures built from the module's own examples: every variant is the conforming example with one change."""

import shutil
from pathlib import Path

import pytest

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.model import Finding, TechnicalDesign
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design

MODULE_ROOT = Path(__file__).resolve().parents[2]
CONFORMING_FOLDER = MODULE_ROOT / "examples" / "conforming" / "library-catalogue-system"
CONFORMING_EXAMPLE = CONFORMING_FOLDER / "technical-design.md"
NEAR_MISS_EXAMPLE = MODULE_ROOT / "examples" / "near-miss" / "library-catalogue-system" / "technical-design.md"
NEAR_MISS_FINDINGS = MODULE_ROOT / "examples" / "near-miss" / "expected-findings.yaml"
DESIGNS = Path("products") / "library-catalogue" / "designs"


@pytest.fixture(scope="session")
def conforming_text() -> str:
    return CONFORMING_EXAMPLE.read_text(encoding="utf-8")


@pytest.fixture
def workspace(tmp_path: Path) -> Path:
    """A repository holding the conforming design at its home, with no lock."""
    (tmp_path / ".git").mkdir()
    shutil.copytree(CONFORMING_FOLDER, tmp_path / DESIGNS / CONFORMING_FOLDER.name)
    return tmp_path


@pytest.fixture
def design_path(workspace: Path) -> Path:
    return workspace / DESIGNS / CONFORMING_FOLDER.name / "technical-design.md"


def changed(text: str, *replacements: tuple[str, str]) -> str:
    """The text with each `old` replaced by `new`; each `old` must occur exactly once, so a fixture cannot drift."""
    for old, new in replacements:
        assert text.count(old) == 1, f"expected exactly one {old!r}"
        text = text.replace(old, new)
    return text


def variant(text: str, *replacements: tuple[str, str]) -> TechnicalDesign:
    return parse_technical_design(changed(text, *replacements))


def located(findings: list[Finding], check: CheckCode | None = None) -> list[tuple[str, str]]:
    return [(finding.check.value, finding.at) for finding in findings if check is None or finding.check is check]
