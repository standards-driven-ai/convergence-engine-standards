"""The module's examples are the tool's first fixtures (definition.md § Examples)."""

import yaml

from technical_design_checks.services.check_technical_design import check_technical_design_file
from tests.conftest import CONFORMING_EXAMPLE, NEAR_MISS_EXAMPLE, NEAR_MISS_FINDINGS, located


def test_the_conforming_example_produces_no_finding() -> None:
    assert check_technical_design_file(CONFORMING_EXAMPLE) == []


def test_the_near_miss_produces_exactly_its_expected_findings() -> None:
    expected = yaml.safe_load(NEAR_MISS_FINDINGS.read_text(encoding="utf-8"))["rule_based"]

    findings = check_technical_design_file(NEAR_MISS_EXAMPLE)

    assert sorted(located(findings)) == sorted((item["check"], item["at"]) for item in expected)
