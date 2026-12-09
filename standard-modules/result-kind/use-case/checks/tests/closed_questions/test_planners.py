"""Each closed-question check's planner and conclusion: what it asks, of which items, and what a no makes."""

from pathlib import Path

import pytest

from tests.closed_questions.fakes import FakeClient, no_at, run_closed_questions
from tests.conftest import CONFORMING_EXAMPLE, changed, located
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.closed_questions import QuestionItem
from use_case_checks.services.check_closed_questions import plan_closed_questions_for_file


def asked(path: Path, check: CheckCode, root: Path | None = None) -> list[QuestionItem]:
    plan = plan_closed_questions_for_file(path, root or path.parents[1])
    return [item for item in plan.items if item.check is check]


def written(tmp_path: Path, text: str, *replacements: tuple[str, str]) -> Path:
    """The conforming example, changed, beside a copy of the stored sources."""
    (tmp_path / "use-cases").mkdir()
    for source in (CONFORMING_EXAMPLE.parents[1] / "sources").iterdir():
        (tmp_path / source.name).write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    path = tmp_path / "use-cases" / "renew-a-library-loan.md"
    path.write_text(changed(text, *replacements), encoding="utf-8")
    return path


class TestOneGoal:
    def test_asks_once_of_the_whole_use_case(self) -> None:
        (item,) = asked(CONFORMING_EXAMPLE, CheckCode.ONE_GOAL)
        assert item.at == "Goal"
        assert item.item.startswith("Keep a borrowed item longer") and not item.item.endswith("[S1]")
        assert "## Actor" in item.state and "use_case_uuid" not in item.state

    def test_a_no_is_a_finding_at_the_goal(self) -> None:
        findings = run_closed_questions(CONFORMING_EXAMPLE, FakeClient(no_at(("USE_CASE_ONE_GOAL", "Goal"))))
        assert located(findings) == [("USE_CASE_ONE_GOAL", "Goal")]

    def test_a_finding_keeps_the_passage_that_decided_it(self) -> None:
        (finding,) = run_closed_questions(CONFORMING_EXAMPLE, FakeClient(no_at(("USE_CASE_ONE_GOAL", "Goal"))))
        assert finding.passage.startswith("Keep a borrowed item longer")

    def test_a_yes_is_no_finding(self) -> None:
        assert run_closed_questions(CONFORMING_EXAMPLE, FakeClient()) == []


class TestObservable:
    def test_asks_of_every_flow_step_and_criterion(self) -> None:
        places = [item.at for item in asked(CONFORMING_EXAMPLE, CheckCode.OBSERVABLE)]
        assert places[:4] == ["step 1", "step 2", "step 3", "step 4"]
        assert {"A1 step 1", "A1 step 2", "E4 step 1", "AC-1", "AC-10", "QC-2"} <= set(places)
        assert len(places) == 4 + 2 + 4 + 10 + 2

    def test_a_criterion_is_asked_with_its_given_when_then_and_not(self) -> None:
        (item,) = [item for item in asked(CONFORMING_EXAMPLE, CheckCode.OBSERVABLE) if item.at == "AC-3"]
        assert "**Then** its due date becomes 21 days after today" in item.state
        assert "**Not**" in item.state and "Covers" not in item.state and "Sources" not in item.state

    def test_a_no_is_a_finding_at_the_part(self) -> None:
        findings = run_closed_questions(CONFORMING_EXAMPLE, FakeClient(no_at(("USE_CASE_OBSERVABLE", "A1 step 2"))))
        assert located(findings) == [("USE_CASE_OBSERVABLE", "A1 step 2")]


class TestOneBehaviour:
    def test_asks_of_each_acceptance_criterion_then(self) -> None:
        items = asked(CONFORMING_EXAMPLE, CheckCode.ONE_BEHAVIOUR)
        assert [item.at for item in items] == [f"AC-{n}" for n in range(1, 11)]
        assert items[0].item == "each item on loan is listed with its due date"

    def test_never_asks_of_a_quality_criterion(self) -> None:
        assert not any(item.at.startswith("QC-") for item in asked(CONFORMING_EXAMPLE, CheckCode.ONE_BEHAVIOUR))

    def test_a_no_is_a_finding(self) -> None:
        findings = run_closed_questions(CONFORMING_EXAMPLE, FakeClient(no_at(("USE_CASE_ONE_BEHAVIOUR", "AC-6"))))
        assert located(findings) == [("USE_CASE_ONE_BEHAVIOUR", "AC-6")]


class TestNegativeTest:
    def test_asks_only_of_criteria_without_a_not_line(self) -> None:
        assert [item.at for item in asked(CONFORMING_EXAMPLE, CheckCode.NEGATIVE_TEST)] == ["AC-1", "AC-4", "AC-8", "AC-9"]

    def test_a_not_line_takes_a_criterion_out(self, tmp_path: Path, conforming_text: str) -> None:
        path = written(
            tmp_path,
            conforming_text,
            (
                "- **Then** each item on loan is listed with its due date\n",
                "- **Then** each item on loan is listed with its due date\n- **Not** an item is listed twice\n",
            ),
        )
        assert "AC-1" not in [item.at for item in asked(path, CheckCode.NEGATIVE_TEST, tmp_path)]

    def test_a_no_is_a_finding(self) -> None:
        findings = run_closed_questions(CONFORMING_EXAMPLE, FakeClient(no_at(("USE_CASE_NEGATIVE_TEST", "AC-8"))))
        assert located(findings) == [("USE_CASE_NEGATIVE_TEST", "AC-8")]


class TestMeasurableQuality:
    def test_asks_of_each_quality_criterion_then(self) -> None:
        items = asked(CONFORMING_EXAMPLE, CheckCode.MEASURABLE_QUALITY)
        assert [(item.at, item.item) for item in items] == [
            ("QC-1", "the new due date is shown within 2 seconds for at least 95 of every 100 renewals"),
            ("QC-2", "no violations are reported"),
        ]

    def test_an_adjective_alone_answered_no_is_a_finding(self, tmp_path: Path, conforming_text: str) -> None:
        path = written(
            tmp_path,
            conforming_text,
            (
                "- **Then** the new due date is shown within 2 seconds for at least 95 of every 100 renewals",
                "- **Then** renewing feels fast",
            ),
        )
        client = FakeClient(lambda item: item.check is CheckCode.MEASURABLE_QUALITY and "fast" in item.item)
        assert located(run_closed_questions(path, client, tmp_path)) == [("USE_CASE_MEASURABLE_QUALITY", "QC-1")]


class TestSourceSupports:
    def test_asks_of_every_statement_with_its_sources_stored_text(self) -> None:
        items = asked(CONFORMING_EXAMPLE, CheckCode.SOURCE_SUPPORTS)
        places = [item.at for item in items]
        assert places[:2] == ["Goal", "Actor"] and {"T1", "step 3", "E2 step 1", "AC-3", "QC-2", "C-1", "OS-2"} <= set(places)
        (actor,) = [item for item in items if item.at == "Actor"]
        assert "Source S1" in actor.state and "Source S3" in actor.state and "axe for the WCAG 2.2" in actor.state

    def test_a_no_is_a_finding(self) -> None:
        findings = run_closed_questions(CONFORMING_EXAMPLE, FakeClient(no_at(("USE_CASE_SOURCE_SUPPORTS", "C-1"))))
        assert located(findings) == [("USE_CASE_SOURCE_SUPPORTS", "C-1")]

    def test_an_unreadable_source_is_a_finding_and_its_statements_are_not_asked(self, tmp_path: Path, conforming_text: str) -> None:
        path = written(tmp_path, conforming_text)
        (tmp_path / "ruling-loan-renewals.md").unlink()
        client = FakeClient()
        findings = run_closed_questions(path, client, tmp_path)
        assert located(findings) == [("USE_CASE_SOURCE_SUPPORTS", "S2")]
        assert "no record `3c6a3a26-0f31-4e0d-bd61-3bcfdcee5ff4` is stored" in findings[0].reason
        supports = {item.at for item in client.asked if item.check is CheckCode.SOURCE_SUPPORTS}
        assert "AC-1" in supports and "AC-3" not in supports and "step 1" not in supports

    def test_with_nothing_stored_every_source_is_a_finding(self, tmp_path: Path) -> None:
        (tmp_path / "use-case.md").write_text(CONFORMING_EXAMPLE.read_text(encoding="utf-8"), encoding="utf-8")
        findings = run_closed_questions(tmp_path / "use-case.md", FakeClient(), tmp_path)
        assert located(findings) == [("USE_CASE_SOURCE_SUPPORTS", source) for source in ("S1", "S2", "S3")]

    @pytest.mark.parametrize(
        ("locator", "stored", "readable"),
        [
            ("`docs/accessibility.md`", {"docs/accessibility.md": "The catalogue meets WCAG 2.2 A and AA.\n"}, True),
            ("`docs/accessibility.md`", {}, False),
            ("`../outside.md`", {}, False),
            ("https://example.org/wcag", {"capture.md": "---\nsource: https://example.org/wcag\n---\n\nWCAG 2.2 A and AA.\n"}, True),
            ("https://example.org/wcag", {"capture.md": "---\nsource: {url: https://example.org/wcag}\n---\n\nWCAG.\n"}, True),
            ("https://example.org/wcag", {}, False),
            (
                "https://example.org/wcag",
                {
                    "wcag/source.md": "---\nsource: {url: https://example.org/wcag, fetched_at: 2026-12-08T10:00:00Z}\n"
                    "content_path: content.html\n---\n",
                    "wcag/content.html": "<p>WCAG 2.2 A and AA</p>\n",
                },
                True,
            ),
            (
                "https://example.org/wcag",
                {"wcag/source.md": "---\nsource: https://example.org/wcag\ncontent_path: ../../x.html\n---\n"},
                False,
            ),
            (
                "https://example.org/wcag",
                {"wcag/source.md": "---\nsource: https://example.org/wcag\ncontent_path: missing.html\n---\n"},
                False,
            ),
            ("the member's statement of 2026-11-30 in `notes/statement.md`", {"notes/statement.md": "WCAG 2.2 A and AA.\n"}, True),
            ("the member's statement of 2026-11-30 at the desk", {}, False),
        ],
    )
    def test_each_locator_is_read_only_from_what_is_stored(
        self, tmp_path: Path, conforming_text: str, locator: str, stored: dict[str, str], readable: bool
    ) -> None:
        (old,) = [line for line in conforming_text.splitlines() if line.startswith("- **S3** ")]
        path = written(tmp_path, conforming_text, (old, f"- **S3** ruling: {locator}"))
        for relative, text in stored.items():
            (tmp_path / relative).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / relative).write_text(text, encoding="utf-8")
        findings = run_closed_questions(path, FakeClient(), tmp_path)
        assert located(findings) == ([] if readable else [("USE_CASE_SOURCE_SUPPORTS", "S3")])
