"""USE_CASE_ONE_GOAL's planner: one question, asked of the whole use case."""

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.closed_questions import QuestionItem
from use_case_checks.domain.model import UseCase
from use_case_checks.domain.vocabulary import GOAL


def plan_one_goal(use_case: UseCase, body: str) -> tuple[QuestionItem, ...]:
    goal = use_case.part(GOAL)
    return (QuestionItem(CheckCode.ONE_GOAL, GOAL, goal.text if goal else "", body.strip()),)
