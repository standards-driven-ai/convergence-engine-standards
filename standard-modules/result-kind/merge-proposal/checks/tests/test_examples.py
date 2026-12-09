"""The module's examples are the tool's first fixtures (definition.md § Examples)."""

import yaml

from merge_proposal_checks.services.check_merge_proposal import check_merge_proposal_file
from tests.conftest import DESIGN_WORK_EXAMPLE, NEAR_MISS_EXAMPLE, NEAR_MISS_FINDINGS, UPKEEP_EXAMPLE, located


def test_each_conforming_example_produces_no_finding() -> None:
    assert check_merge_proposal_file(DESIGN_WORK_EXAMPLE) == []
    assert check_merge_proposal_file(UPKEEP_EXAMPLE) == []


def test_the_near_miss_produces_exactly_its_expected_findings() -> None:
    expected = yaml.safe_load(NEAR_MISS_FINDINGS.read_text(encoding="utf-8"))["rule_based"]

    findings = check_merge_proposal_file(NEAR_MISS_EXAMPLE)

    assert sorted(located(findings)) == sorted((item["check"], item["at"]) for item in expected)
