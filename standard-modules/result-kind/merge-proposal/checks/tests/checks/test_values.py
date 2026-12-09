import pytest

from merge_proposal_checks.domain.check_codes import CheckCode
from merge_proposal_checks.utils.checks.values import check_values
from tests.conftest import Result, located

VALUES = CheckCode.VALUES.value


def test_both_conforming_examples_pass(design_work: Result, upkeep: Result) -> None:
    assert check_values(design_work) == []
    assert check_values(upkeep) == []


@pytest.mark.parametrize(
    ("field", "sub_field", "value"),
    [
        ("repository", "clone", ""),
        ("repository", "workspace_reference", None),
        ("proposal", "id", 12),
        ("proposal", "address", "git.example.org/team/example-app/pulls/12"),
        ("head", "branch", ""),
        ("head", "commit", "3f9c2a1"),
        ("base", "branch", 7),
        ("base", "commit", "main"),
        ("checked_against", "kernel", "9ee3324"),
        ("state", "status", "approved"),
        ("state", "merge_commit", "7a8b9c0"),
    ],
)
def test_a_sub_field_out_of_its_form_is_named(design_work: Result, field: str, sub_field: str, value: object) -> None:
    design_work[field][sub_field] = value

    assert located(check_values(design_work)) == [(VALUES, f"{field}.{sub_field}")]


def test_an_absent_field_or_one_that_is_not_a_mapping_is_left_to_the_fields_check(design_work: Result) -> None:
    del design_work["head"]["commit"]
    design_work["base"] = "main"
    design_work["checks"] = "tests passed"
    design_work["checked_against"]["standards"] = ["http-apis"]

    assert check_values(design_work) == []


def test_a_standard_module_with_a_slug_out_of_form_is_named(design_work: Result) -> None:
    design_work["checked_against"]["standards"] = {"HTTP APIs": "1.0.0"}

    assert located(check_values(design_work)) == [(VALUES, "checked_against.standards.HTTP APIs")]


def test_a_standard_module_with_neither_a_version_nor_a_commit_is_named(design_work: Result) -> None:
    design_work["checked_against"]["standards"] = {"http-apis": "latest"}

    assert located(check_values(design_work)) == [(VALUES, "checked_against.standards.http-apis")]


def test_a_standard_module_pinned_by_commit_passes(design_work: Result) -> None:
    design_work["checked_against"]["standards"] = {"http-apis": "9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a0b"}

    assert check_values(design_work) == []


def test_a_check_named_twice_or_not_by_text_is_named(design_work: Result) -> None:
    design_work["checks"] = [
        {"check": "tests", "outcome": "passed"},
        {"check": "tests", "outcome": "failed"},
        {"check": "", "outcome": "passed"},
        "lint",
    ]

    findings = check_values(design_work)

    assert located(findings) == [(VALUES, "checks[1].check"), (VALUES, "checks[2].check")]
    assert "repeats" in findings[0].reason


def test_an_outcome_other_than_passed_or_failed_is_named(design_work: Result) -> None:
    design_work["checks"][2]["outcome"] = "skipped"

    assert located(check_values(design_work)) == [(VALUES, "checks[2].outcome")]
