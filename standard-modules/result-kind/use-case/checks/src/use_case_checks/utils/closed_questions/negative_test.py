"""USE_CASE_NEGATIVE_TEST's planner: each acceptance criterion without a Not line."""

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.closed_questions import QuestionItem
from use_case_checks.domain.model import UseCase
from use_case_checks.domain.vocabulary import ACCEPTANCE_CRITERIA, GIVEN, NOT, THEN, WHEN
from use_case_checks.utils.statements import entry_text


def plan_negative_test(use_case: UseCase) -> tuple[QuestionItem, ...]:
    return tuple(
        QuestionItem(CheckCode.NEGATIVE_TEST, entry.name, text, text)
        for entry in use_case.entries(ACCEPTANCE_CRITERIA)
        if NOT not in entry.labels
        for text in (entry_text(entry, GIVEN, WHEN, THEN),)
    )
