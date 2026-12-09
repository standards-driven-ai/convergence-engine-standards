"""The closed-question checks' conclusion: every question fails on no, with its check's reason."""

from collections.abc import Iterable

from use_case_checks.domain.closed_questions import CLOSED_QUESTIONS, DecidedAnswer
from use_case_checks.domain.model import Finding


def conclude(answers: Iterable[DecidedAnswer]) -> list[Finding]:
    return [
        Finding(answer.check, answer.at, CLOSED_QUESTIONS[answer.check].finding_reason, answer.passage)
        for answer in answers
        if not answer.is_yes
    ]
