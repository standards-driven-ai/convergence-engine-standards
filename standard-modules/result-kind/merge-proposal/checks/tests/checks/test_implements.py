import pytest

from merge_proposal_checks.domain.check_codes import CheckCode
from merge_proposal_checks.utils.checks.implements import check_implements
from tests.conftest import Result, located

IMPLEMENTS = CheckCode.IMPLEMENTS.value


def test_both_forms_pass_as_in_the_conforming_examples(design_work: Result, upkeep: Result) -> None:
    assert check_implements(design_work) == []
    assert check_implements(upkeep) == []


def test_an_absent_implements_is_left_to_the_fields_check(design_work: Result) -> None:
    del design_work["implements"]

    assert check_implements(design_work) == []


def test_an_implements_that_is_not_a_mapping_is_named(design_work: Result) -> None:
    design_work["implements"] = "pair-a-round"

    assert located(check_implements(design_work)) == [(IMPLEMENTS, "implements")]


def test_mixing_the_two_forms_is_one_finding(design_work: Result) -> None:
    design_work["implements"]["scope"] = "pairing rules"

    findings = check_implements(design_work)

    assert located(findings) == [(IMPLEMENTS, "implements")]
    assert "mixes" in findings[0].reason


def test_holding_neither_form_is_named_with_each_stray_sub_field(design_work: Result) -> None:
    design_work["implements"] = {"ticket": "EX-12"}

    findings = check_implements(design_work)

    assert located(findings) == [(IMPLEMENTS, "implements.ticket"), (IMPLEMENTS, "implements")]
    assert "neither" in findings[1].reason


def test_a_stray_sub_field_beside_one_form_is_named(design_work: Result) -> None:
    design_work["implements"]["ticket"] = "EX-12"

    assert located(check_implements(design_work)) == [(IMPLEMENTS, "implements.ticket")]


def test_a_missing_design_work_sub_field_is_named(design_work: Result) -> None:
    del design_work["implements"]["fulfils"]

    assert located(check_implements(design_work)) == [(IMPLEMENTS, "implements.fulfils")]


@pytest.mark.parametrize(
    ("sub_field", "value"),
    [
        ("design_uuid", "1B4E28BA-2FA1-4D3B-8A5F-6C2D9E0F7A31"),
        ("fulfils", []),
        ("fulfils", "pair-a-round"),
        ("fulfils", ["pair-a-round", ""]),
    ],
)
def test_a_design_work_sub_field_out_of_its_form_is_named(design_work: Result, sub_field: str, value: object) -> None:
    design_work["implements"][sub_field] = value

    assert located(check_implements(design_work)) == [(IMPLEMENTS, f"implements.{sub_field}")]


def test_a_missing_upkeep_sub_field_is_named(upkeep: Result) -> None:
    del upkeep["implements"]["scope"]

    assert located(check_implements(upkeep)) == [(IMPLEMENTS, "implements.scope")]


def test_a_standard_that_is_not_a_mapping_is_named(upkeep: Result) -> None:
    upkeep["implements"]["standard"] = "dependencies"

    assert located(check_implements(upkeep)) == [(IMPLEMENTS, "implements.standard")]


def test_a_standard_missing_its_version_or_holding_more_is_named(upkeep: Result) -> None:
    del upkeep["implements"]["standard"]["version"]
    upkeep["implements"]["standard"]["section"] = "Upkeep"

    assert located(check_implements(upkeep)) == [
        (IMPLEMENTS, "implements.standard.version"),
        (IMPLEMENTS, "implements.standard.section"),
    ]


@pytest.mark.parametrize(
    ("sub_field", "value"),
    [
        ("module_uuid", "dependencies"),
        ("module_slug", "Dependencies"),
        ("version", "main"),
        ("version", "5d6e7f8091a2b3c4d5e6f708192a3b4c5d6e7f80"),
    ],
)
def test_a_standard_sub_field_out_of_its_form_is_named(upkeep: Result, sub_field: str, value: str) -> None:
    upkeep["implements"]["standard"][sub_field] = value

    assert located(check_implements(upkeep)) == [(IMPLEMENTS, f"implements.standard.{sub_field}")]


def test_a_design_cited_with_a_commit_is_named(design_work: Result) -> None:
    design_work["implements"]["read_at_commit"] = "5e1d7c3b9a2f4e6d8c0b1a2f3e4d5c6b7a8f9e0d"

    assert located(check_implements(design_work)) == [(IMPLEMENTS, "implements.read_at_commit")]


def test_a_scope_of_more_than_one_line_is_named(upkeep: Result) -> None:
    upkeep["implements"]["scope"] = "dependency update\nand a drift fix"

    assert located(check_implements(upkeep)) == [(IMPLEMENTS, "implements.scope")]
