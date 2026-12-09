import pytest

from tests.conftest import ADD_A_BLOCKING_QUESTION, BLOCKING_QUESTION, changed, located
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.model import UseCase
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.open_questions import check_open_questions

OPEN_QUESTIONS = CheckCode.OPEN_QUESTIONS.value
AFFECTS = "- **Affects:** A1, AC-5\n"
CONFIRMED = (
    "supplied_by_member_uuid: 82f33667-de4c-4fe4-9a14-c302835369b1\n",
    "supplied_by_member_uuid: 82f33667-de4c-4fe4-9a14-c302835369b1\n"
    "ratified: {member_uuid: 82f33667-de4c-4fe4-9a14-c302835369b1, capability: confirm-use-case, grant: null, "
    'ratified_on: 2026-12-01, source: "https://example.org/review/1"}\n',
)
SECOND_QUESTION = (
    "### Q-2: Is a renewal refused when the item has a waiting list?\n\n"
    "- **Affects:** E1, AC-7\n- **Settles it:** The member who requested this use case.\n"
)


def with_question(text: str, *replacements: tuple[str, str]) -> UseCase:
    return parse_use_case(changed(changed(text, ADD_A_BLOCKING_QUESTION), *replacements))


def test_a_use_case_with_no_open_question_passes(conforming_text: str) -> None:
    assert check_open_questions(parse_use_case(conforming_text)) == []


def test_a_draft_may_carry_a_blocking_question(conforming_text: str) -> None:
    assert check_open_questions(with_question(conforming_text)) == []


@pytest.mark.parametrize(
    ("line", "label"), [(AFFECTS, "Affects"), ("- **Settles it:** The member who requested this use case.\n", "Settles it")]
)
def test_a_question_lacking_a_line_is_named(conforming_text: str, line: str, label: str) -> None:
    findings = check_open_questions(with_question(conforming_text, (line, "")))

    assert located(findings) == [(OPEN_QUESTIONS, "Q-1")]
    assert label in findings[0].reason


@pytest.mark.parametrize("affected", ["Goal", "Actor", "T1", "step 3", "A1", "E2 step 1", "AC-3", "QC-2", "C-1", "OS-2", "Goal, AC-3"])
def test_affects_naming_parts_and_identifiers_of_this_use_case_passes(conforming_text: str, affected: str) -> None:
    use_case = with_question(conforming_text, (AFFECTS, f"- **Affects:** {affected}\n"))

    assert check_open_questions(use_case) == []


@pytest.mark.parametrize("affected", ["AC-11", "step 9", "E5", "Main Flow", "S1", "Q-1"])
def test_affects_naming_nothing_in_this_use_case_is_named(conforming_text: str, affected: str) -> None:
    findings = check_open_questions(with_question(conforming_text, (AFFECTS, f"- **Affects:** {affected}\n")))

    assert located(findings) == [(OPEN_QUESTIONS, "Q-1")]
    assert affected in findings[0].reason


@pytest.mark.parametrize("affected", ["None", "None, AC-3", "AC-3, None"])
def test_a_question_that_affects_nothing_belongs_in_the_backlog(conforming_text: str, affected: str) -> None:
    findings = check_open_questions(with_question(conforming_text, (AFFECTS, f"- **Affects:** {affected}\n")))

    assert located(findings) == [(OPEN_QUESTIONS, "Q-1")]
    assert "backlog" in findings[0].reason


def test_a_confirmed_use_case_with_no_open_question_passes(conforming_text: str) -> None:
    assert check_open_questions(parse_use_case(changed(conforming_text, CONFIRMED))) == []


def test_a_confirmed_use_case_with_a_blocking_question_is_named(conforming_text: str) -> None:
    findings = check_open_questions(with_question(conforming_text, CONFIRMED))

    assert located(findings) == [(OPEN_QUESTIONS, "Q-1")]
    assert "confirmation mark" in findings[0].reason


def test_a_confirmed_use_case_names_every_open_question(conforming_text: str) -> None:
    use_case = with_question(conforming_text, CONFIRMED, (BLOCKING_QUESTION, f"{BLOCKING_QUESTION}\n{SECOND_QUESTION}"))

    assert located(check_open_questions(use_case)) == [(OPEN_QUESTIONS, "Q-1"), (OPEN_QUESTIONS, "Q-2")]


def test_a_confirmed_use_case_with_a_question_that_affects_nothing_is_named_for_both(conforming_text: str) -> None:
    findings = check_open_questions(with_question(conforming_text, CONFIRMED, (AFFECTS, "- **Affects:** None\n")))

    reasons = [finding.reason for finding in findings]
    assert located(findings) == [(OPEN_QUESTIONS, "Q-1"), (OPEN_QUESTIONS, "Q-1")]
    assert any("backlog" in reason for reason in reasons)
    assert any("confirmation mark" in reason for reason in reasons)
