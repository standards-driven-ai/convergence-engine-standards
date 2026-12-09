"""Fixtures built from the module's own examples: every variant is a conforming example with one change."""

from pathlib import Path
from typing import Any

import pytest
import yaml

from merge_proposal_checks.domain.check_codes import CheckCode
from merge_proposal_checks.domain.model import Finding

MODULE_ROOT = Path(__file__).resolve().parents[2]
DESIGN_WORK_EXAMPLE = MODULE_ROOT / "examples" / "conforming" / "pair-a-round.yaml"
UPKEEP_EXAMPLE = MODULE_ROOT / "examples" / "conforming" / "update-a-date-library.yaml"
NEAR_MISS_EXAMPLE = MODULE_ROOT / "examples" / "near-miss" / "pair-a-round.yaml"
NEAR_MISS_FINDINGS = MODULE_ROOT / "examples" / "near-miss" / "expected-findings.yaml"

type Result = dict[object, Any]


def load(path: Path) -> Result:
    loaded: Result = yaml.safe_load(path.read_text(encoding="utf-8"))
    return loaded


@pytest.fixture
def design_work() -> Result:
    """A fresh copy of the conforming design-work example, for a test to change."""
    return load(DESIGN_WORK_EXAMPLE)


@pytest.fixture
def upkeep() -> Result:
    """A fresh copy of the conforming upkeep example, for a test to change."""
    return load(UPKEEP_EXAMPLE)


def located(findings: list[Finding], check: CheckCode | None = None) -> list[tuple[str, str]]:
    return [(finding.check.value, finding.at) for finding in findings if check is None or finding.check is check]
