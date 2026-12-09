"""The kernel's closed-question provider API, version 1: `plan` and `conclude`, plain data both ways."""

from pathlib import Path

from tests.conftest import CONFORMING_EXAMPLE
from use_case_checks.domain.check_codes import CLOSED_QUESTION_CHECKS, CheckCode
from use_case_checks.domain.model import Finding
from use_case_checks.handlers.closed_questions import conclude, finding_message, plan

EXAMPLES = CONFORMING_EXAMPLE.parents[1]


def test_declares_every_check_with_its_question_and_review_agent_form() -> None:
    planned = plan(root=str(EXAMPLES), module_root=str(EXAMPLES), record_paths=[])
    assert [check["check_id"] for check in planned["checks"]] == [str(check) for check in CLOSED_QUESTION_CHECKS]
    assert all(check["question"].endswith("?") and check["yes"] and check["no"] for check in planned["checks"])
    assert all(check["review_agent_instructions"] for check in planned["checks"])
    assert planned["items"] == [] and planned["findings"] == []


def test_plans_each_record_by_its_path() -> None:
    paths = ["conforming/renew-a-library-loan.md", "near-miss/renew-a-library-loan.md"]
    planned = plan(root=str(EXAMPLES), module_root=str(EXAMPLES), record_paths=paths)
    assert {item["path"] for item in planned["items"]} == set(paths)
    (ac3,) = [
        item for item in planned["items"] if item["path"] == paths[1] and item["check_id"] == "USE_CASE_OBSERVABLE" and item["at"] == "AC-3"
    ]
    assert "`due_date` column" in ac3["state"]
    assert planned["findings"] == []


def test_a_file_that_is_not_a_use_case_is_a_finding_never_a_pass(tmp_path: Path) -> None:
    (tmp_path / "broken.md").write_text("no header here\n", encoding="utf-8")
    planned = plan(root=str(tmp_path), module_root=str(tmp_path), record_paths=["broken.md"])
    ((check_id, path, message),) = planned["findings"]
    assert (check_id, path) == ("USE_CASE_READABLE", "broken.md") and "cannot be read as a use case" in message
    assert planned["items"] == []


def test_concludes_a_no_as_a_finding_and_a_yes_as_none() -> None:
    decided = [
        {
            "check_id": "USE_CASE_OBSERVABLE",
            "path": "near-miss/renew-a-library-loan.md",
            "at": "AC-3",
            "answer": "no",
            "passage": "the renewal service sets",
        },
        {
            "check_id": "USE_CASE_OBSERVABLE",
            "path": "near-miss/renew-a-library-loan.md",
            "at": "AC-2",
            "answer": "yes",
            "passage": "Renew is offered",
        },
    ]
    ((check_id, path, message),) = conclude(root=str(EXAMPLES), module_root=str(EXAMPLES), decided=decided)
    assert (check_id, path) == ("USE_CASE_OBSERVABLE", "near-miss/renew-a-library-loan.md")
    assert message.startswith("AC-3: says how the product is built")
    assert message.endswith("(decided by «the renewal service sets»)")


def test_nothing_decided_nothing_concluded() -> None:
    assert conclude(root=str(EXAMPLES), module_root=str(EXAMPLES), decided=[]) == []


def test_a_finding_without_a_passage_quotes_nothing() -> None:
    assert finding_message(Finding(CheckCode.OBSERVABLE, "AC-3", "says how")) == "AC-3: says how"
