"""A fake closed-question client: the tests never call the real service, and no use case leaves the machine."""

from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from use_case_checks.domain.closed_questions import DecidedAnswer, QuestionItem
from use_case_checks.domain.model import Finding
from use_case_checks.services.check_closed_questions import conclude_closed_questions, plan_closed_questions_for_file

EXAMPLES_ROOT = Path(__file__).resolve().parents[3] / "examples"


def always_yes(item: QuestionItem) -> bool:
    return False


@dataclass
class FakeClient:
    """Answers no where `says_no` holds for an item, yes everywhere else, and keeps what it was asked."""

    says_no: Callable[[QuestionItem], bool] = always_yes
    asked: list[QuestionItem] = field(default_factory=list)

    def answer(self, items: tuple[QuestionItem, ...]) -> list[DecidedAnswer]:
        self.asked.extend(items)
        return [DecidedAnswer(item.check, item.at, not self.says_no(item), item.item) for item in items]


def no_at(*places: tuple[str, str]) -> Callable[[QuestionItem], bool]:
    """A judge that says no exactly at these (check, at) places."""
    return lambda item: (item.check.value, item.at) in places


def run_closed_questions(path: Path, client: FakeClient, root: Path = EXAMPLES_ROOT) -> list[Finding]:
    """Plan, ask the fake, conclude: the kernel's part, with every answer settled."""
    plan = plan_closed_questions_for_file(path, root)
    return [*plan.findings, *conclude_closed_questions(client.answer(plan.items))]
