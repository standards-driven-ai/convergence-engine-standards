"""USE_CASE_MEASURABLE_QUALITY's planner: each quality criterion's Then."""

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.closed_questions import QuestionItem
from use_case_checks.domain.model import UseCase
from use_case_checks.domain.vocabulary import GIVEN, QUALITY_CRITERIA, THEN, WHEN
from use_case_checks.utils.statements import entry_text


def plan_measurable_quality(use_case: UseCase) -> tuple[QuestionItem, ...]:
    return tuple(
        QuestionItem(CheckCode.MEASURABLE_QUALITY, entry.name, " ".join(entry.values_of(THEN)), entry_text(entry, GIVEN, WHEN, THEN))
        for entry in use_case.entries(QUALITY_CRITERIA)
    )
