import pytest

from merge_proposal_checks.domain.check_codes import CheckCode
from merge_proposal_checks.utils.checks.state import check_state
from tests.conftest import Result, located

STATE = CheckCode.STATE.value
MERGE_COMMIT = "7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b"


def test_a_merged_result_with_its_merge_commit_passes(upkeep: Result) -> None:
    assert check_state(upkeep) == []


@pytest.mark.parametrize("status", ["draft", "open", "closed"])
def test_an_unmerged_result_without_a_merge_commit_passes(design_work: Result, status: str) -> None:
    design_work["state"]["status"] = status

    assert check_state(design_work) == []


def test_a_merged_result_without_a_merge_commit_is_named(upkeep: Result) -> None:
    del upkeep["state"]["merge_commit"]

    findings = check_state(upkeep)

    assert located(findings) == [(STATE, "state.merge_commit")]
    assert "missing" in findings[0].reason


@pytest.mark.parametrize("status", ["draft", "open", "closed"])
def test_an_unmerged_result_with_a_merge_commit_is_named(design_work: Result, status: str) -> None:
    design_work["state"] = {"status": status, "merge_commit": MERGE_COMMIT}

    findings = check_state(design_work)

    assert located(findings) == [(STATE, "state.merge_commit")]
    assert status in findings[0].reason


@pytest.mark.parametrize("state", ["merged", {"merge_commit": MERGE_COMMIT}, {"status": "approved", "merge_commit": MERGE_COMMIT}])
def test_a_state_that_is_not_a_mapping_or_has_no_valid_status_is_left_to_the_other_checks(design_work: Result, state: object) -> None:
    design_work["state"] = state

    assert check_state(design_work) == []
