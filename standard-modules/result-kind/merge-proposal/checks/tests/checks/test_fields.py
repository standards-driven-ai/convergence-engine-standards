from merge_proposal_checks.domain.check_codes import CheckCode
from merge_proposal_checks.utils.checks.fields import check_fields
from tests.conftest import Result, located

FIELDS = CheckCode.FIELDS.value


def test_both_conforming_examples_pass(design_work: Result, upkeep: Result) -> None:
    assert check_fields(design_work) == []
    assert check_fields(upkeep) == []


def test_a_missing_field_is_named(design_work: Result) -> None:
    del design_work["implements"]
    del design_work["state"]

    assert located(check_fields(design_work)) == [(FIELDS, "implements"), (FIELDS, "state")]


def test_a_field_the_shape_does_not_name_is_named(design_work: Result) -> None:
    design_work["host"] = "a vendor"

    assert located(check_fields(design_work)) == [(FIELDS, "host")]


def test_a_field_of_sub_fields_that_is_not_a_mapping_is_named(design_work: Result) -> None:
    design_work["head"] = "feature/pairings"

    findings = check_fields(design_work)

    assert located(findings) == [(FIELDS, "head")]
    assert "not a mapping" in findings[0].reason


def test_a_missing_sub_field_is_named(design_work: Result) -> None:
    del design_work["proposal"]["address"]
    del design_work["checked_against"]["standards"]

    assert located(check_fields(design_work)) == [(FIELDS, "proposal.address"), (FIELDS, "checked_against.standards")]


def test_a_sub_field_the_shape_does_not_name_is_named(design_work: Result) -> None:
    design_work["proposal"]["pull_request_number"] = 12

    assert located(check_fields(design_work)) == [(FIELDS, "proposal.pull_request_number")]


def test_the_optional_sub_fields_may_be_present_or_absent(design_work: Result) -> None:
    del design_work["repository"]["workspace_reference"]
    design_work["state"]["merge_commit"] = "7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b"

    assert check_fields(design_work) == []


def test_standards_that_are_not_a_list_are_named(design_work: Result) -> None:
    design_work["checked_against"]["standards"] = {"http-apis": "1.0.0"}

    assert located(check_fields(design_work)) == [(FIELDS, "checked_against.standards")]


def test_checks_that_are_not_a_list_of_at_least_one_are_named(design_work: Result) -> None:
    design_work["checks"] = []
    assert located(check_fields(design_work)) == [(FIELDS, "checks")]

    design_work["checks"] = {"check": "tests", "outcome": "passed"}
    assert located(check_fields(design_work)) == [(FIELDS, "checks")]


def test_a_check_entry_that_is_not_a_mapping_of_check_and_outcome_is_named(design_work: Result) -> None:
    design_work["checks"] = ["tests", {"check": "types"}, {"check": "lint", "outcome": "passed", "host_run_id": 7}]

    assert located(check_fields(design_work)) == [(FIELDS, "checks[0]"), (FIELDS, "checks[1].outcome"), (FIELDS, "checks[2].host_run_id")]
