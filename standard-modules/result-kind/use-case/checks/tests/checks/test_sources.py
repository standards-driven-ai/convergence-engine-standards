import pytest

from tests.conftest import located, variant
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.sources import check_sources

SOURCES = CheckCode.SOURCES.value
S1 = "- **S1** request: request record `5037b601-7862-466e-ae99-4fa4a6cd6d0d`\n"


def test_every_statement_sourced_and_every_source_cited_passes(conforming_text: str) -> None:
    assert check_sources(parse_use_case(conforming_text)) == []


@pytest.mark.parametrize(
    ("old", "new", "at"),
    [
        ("know the new due date at once. [S1]", "know the new due date at once.", "Goal"),
        ("a keyboard only or a screen reader. [S1, S3]", "a keyboard only or a screen reader.", "Actor"),
        ("can still be renewed today. [S2]", "can still be renewed today.", "Assumptions"),
        ("- The borrower is signed in to the catalogue. [S1]", "- The borrower is signed in to the catalogue.", "Preconditions"),
        ("opens their loans page. [S1]", "opens their loans page.", "T1"),
        ("shows the new due date beside the item. [S2]", "shows the new due date beside the item.", "step 3"),
        ("1. The borrower chooses Renew all. [S1]", "1. The borrower chooses Renew all.", "A1 step 1"),
    ],
)
def test_a_statement_with_no_source_tag_is_named(conforming_text: str, old: str, new: str, at: str) -> None:
    use_case = variant(conforming_text, (old, new))

    findings = check_sources(use_case)

    assert located(findings) == [(SOURCES, at)]
    assert "no source" in findings[0].reason


def test_a_tag_naming_an_unlisted_source_is_named(conforming_text: str) -> None:
    use_case = variant(
        conforming_text, ("shows the new due date beside the item. [S2]", "shows the new due date beside the item. [S2, S9]")
    )

    findings = check_sources(use_case)

    assert located(findings) == [(SOURCES, "step 3")]
    assert "S9" in findings[0].reason


@pytest.mark.parametrize("at", ["AC-1", "C-1", "OS-2"])
def test_a_sources_line_naming_an_unlisted_source_is_named(conforming_text: str, at: str) -> None:
    heading = {"AC-1": "### AC-1: Each loan", "C-1": "### C-1: Renewals", "OS-2": "### OS-2: Renewing"}[at]
    before, after = conforming_text.split(heading, 1)
    after = after.replace("- **Sources:** S1", "- **Sources:** S1, S7", 1)

    findings = check_sources(parse_use_case(before + heading + after))

    assert located(findings) == [(SOURCES, at)]


def test_a_sources_line_holding_something_other_than_tags_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("- **Covers:** E4\n- **Sources:** S1\n", "- **Covers:** E4\n- **Sources:** S1, the request\n"))

    findings = check_sources(use_case)

    assert located(findings) == [(SOURCES, "AC-10")]
    assert "not a source tag" in findings[0].reason


def test_a_source_never_cited_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("## Sources\n\n", "## Sources\n\n- **S4** ruling: `docs/catalogue.md`\n"))

    assert located(check_sources(use_case)) == [(SOURCES, "S4")]


def test_a_source_of_an_unknown_type_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, (S1, S1.replace("request:", "conversation:")))

    findings = check_sources(use_case)

    assert located(findings) == [(SOURCES, "S1")]
    assert "type" in findings[0].reason


def test_a_source_without_type_and_locator_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, (S1, "- **S1** the request\n"))

    assert located(check_sources(use_case)) == [(SOURCES, "S1")]


def test_a_source_with_no_permitted_locator_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, (S1, "- **S1** request: what the borrower asked for\n"))

    findings = check_sources(use_case)

    assert located(findings) == [(SOURCES, "S1")]
    assert "locator" in findings[0].reason


@pytest.mark.parametrize(
    "locator",
    [
        "request record `5037b601-7862-466e-ae99-4fa4a6cd6d0d`",
        '{record_kind: request, record_uuid: 5037b601-7862-466e-ae99-4fa4a6cd6d0d, record_title: "Renew online"}',
        "https://example.org/requests/12",
        "`docs/requests/renew-online.md`",
        "the member's statement of 2026-11-30 in the request thread",
    ],
)
def test_each_permitted_locator_passes(conforming_text: str, locator: str) -> None:
    use_case = variant(conforming_text, (S1, f"- **S1** request: {locator}\n"))

    assert check_sources(use_case) == []


def test_a_supplied_result_source_passes(conforming_text: str) -> None:
    use_case = variant(conforming_text, (S1, "- **S1** supplied-result: `5037b601-7862-466e-ae99-4fa4a6cd6d0d`\n"))

    assert check_sources(use_case) == []
