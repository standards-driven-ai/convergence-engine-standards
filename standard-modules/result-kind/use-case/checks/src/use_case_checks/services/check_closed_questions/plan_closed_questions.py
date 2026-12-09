"""Use case: plan the closed-question checks on one use-case file, and conclude from their settled answers."""

from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from use_case_checks.domain.closed_questions import DecidedAnswer, QuestionItem
from use_case_checks.domain.model import Finding
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.sources import listed_sources
from use_case_checks.utils.closed_questions.conclusion import conclude
from use_case_checks.utils.closed_questions.measurable_quality import plan_measurable_quality
from use_case_checks.utils.closed_questions.negative_test import plan_negative_test
from use_case_checks.utils.closed_questions.observable import plan_observable
from use_case_checks.utils.closed_questions.one_behaviour import plan_one_behaviour
from use_case_checks.utils.closed_questions.one_goal import plan_one_goal
from use_case_checks.utils.closed_questions.source_supports import plan_source_supports
from use_case_checks.utils.files import read_text
from use_case_checks.utils.locators import locate
from use_case_checks.utils.markdown import split_front_matter
from use_case_checks.utils.stored_sources import StoredIndex, index_stored_material, read_source_material


@dataclass(frozen=True, slots=True)
class ClosedQuestionPlan:
    items: tuple[QuestionItem, ...]  # one yes-or-no question each
    findings: tuple[Finding, ...]  # settled without a question: a source that cannot be read


def plan_closed_questions_for_file(path: Path, root: Path, index: StoredIndex | None = None) -> ClosedQuestionPlan:
    """Every closed question the definition asks of the use case at `path`; its sources are read from what `root` stores.

    Raises UseCaseUnreadableError when the file cannot be read as a use case.
    """
    text = read_text(path)
    use_case = parse_use_case(text)
    _, body = split_front_matter(text)
    listed = listed_sources(use_case)
    index = index if index is not None else index_stored_material(root)
    materials = {identifier: read_source_material(locate(bullet), root, index) for identifier, bullet in listed.items()}
    supports, unreadable = plan_source_supports(use_case, listed, materials)
    items = (
        *plan_one_goal(use_case, body),
        *plan_observable(use_case),
        *plan_one_behaviour(use_case),
        *plan_negative_test(use_case),
        *plan_measurable_quality(use_case),
        *supports,
    )
    return ClosedQuestionPlan(items, unreadable)


def conclude_closed_questions(answers: Iterable[DecidedAnswer]) -> list[Finding]:
    """The findings the settled answers make: a no fails its check."""
    return conclude(answers)
