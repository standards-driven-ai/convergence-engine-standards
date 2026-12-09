"""USE_CASE_ONE_BEHAVIOUR's planner: each acceptance criterion's Then."""

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.closed_questions import QuestionItem
from use_case_checks.domain.model import UseCase
from use_case_checks.domain.vocabulary import ACCEPTANCE_CRITERIA, GIVEN, NOT, THEN, WHEN
from use_case_checks.utils.statements import entry_text


def plan_one_behaviour(use_case: UseCase) -> tuple[QuestionItem, ...]:
    return tuple(
        QuestionItem(CheckCode.ONE_BEHAVIOUR, entry.name, " ".join(entry.values_of(THEN)), entry_text(entry, GIVEN, WHEN, THEN, NOT))
        for entry in use_case.entries(ACCEPTANCE_CRITERIA)
    )
