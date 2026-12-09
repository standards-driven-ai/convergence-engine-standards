"""The examples under the closed-question checks, with a fake client standing in for the service."""

import yaml

from tests.closed_questions.fakes import FakeClient, run_closed_questions
from tests.conftest import CONFORMING_EXAMPLE, NEAR_MISS_EXAMPLE, NEAR_MISS_FINDINGS, located
from use_case_checks.domain.check_codes import CLOSED_QUESTION_CHECKS, CheckCode
from use_case_checks.domain.closed_questions import QuestionItem


def names_how_it_is_built(item: QuestionItem) -> bool:
    """The fake's judgment: a statement naming a service or a code identifier is not observable."""
    return item.check is CheckCode.OBSERVABLE and ("service" in item.state or "`" in item.state)


def test_the_conforming_example_produces_no_closed_question_finding() -> None:
    client = FakeClient(names_how_it_is_built)
    assert run_closed_questions(CONFORMING_EXAMPLE, client) == []
    assert {item.check for item in client.asked} == set(CLOSED_QUESTION_CHECKS)


def test_the_near_miss_produces_exactly_its_expected_closed_question_findings() -> None:
    expected = yaml.safe_load(NEAR_MISS_FINDINGS.read_text(encoding="utf-8"))["closed_question"]
    findings = run_closed_questions(NEAR_MISS_EXAMPLE, FakeClient(names_how_it_is_built))
    assert sorted(located(findings)) == sorted((entry["check"], entry["at"]) for entry in expected)
    assert located(findings) == [("USE_CASE_OBSERVABLE", "AC-3")]
