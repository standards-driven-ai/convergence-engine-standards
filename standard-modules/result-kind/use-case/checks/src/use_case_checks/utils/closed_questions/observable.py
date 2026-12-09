"""USE_CASE_OBSERVABLE's planner: each flow step and each criterion."""

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.closed_questions import QuestionItem
from use_case_checks.domain.model import UseCase
from use_case_checks.domain.vocabulary import CRITERION_PARTS, GIVEN, NOT, THEN, WHEN
from use_case_checks.utils.statements import entry_text


def plan_observable(use_case: UseCase) -> tuple[QuestionItem, ...]:
    steps = [(f"step {step.number}", step.text) for step in use_case.main_steps]
    steps += [(f"{flow.name} step {step.number}", step.text) for flow in use_case.flows for step in flow.steps]
    criteria = [(entry.name, entry_text(entry, GIVEN, WHEN, THEN, NOT)) for entry in use_case.entries(*CRITERION_PARTS)]
    return tuple(QuestionItem(CheckCode.OBSERVABLE, at, text, text) for at, text in steps + criteria)
