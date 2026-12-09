from tests.conftest import located, variant
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.parts import check_parts

PARTS = CheckCode.PARTS.value


def test_every_part_present_once_in_order_passes(conforming_text: str) -> None:
    assert check_parts(parse_use_case(conforming_text)) == []


def test_a_missing_part_is_named(conforming_text: str) -> None:
    use_case = variant(
        conforming_text,
        ("## Assumptions\n\n- Dates are the library's local dates, so a loan due today can still be renewed today. [S2]\n\n", ""),
    )

    assert located(check_parts(use_case)) == [(PARTS, "Assumptions")]


def test_a_section_that_is_not_a_part_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("## Sources\n", "## Notes\n\nAn aside.\n\n## Sources\n"))

    assert located(check_parts(use_case)) == [(PARTS, "Notes")]


def test_a_repeated_part_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("## Sources\n", "## Constraints\n\nNone.\n\n## Sources\n"))

    findings = check_parts(use_case)

    assert (PARTS, "Constraints") in located(findings)
    assert any("more than once" in finding.reason for finding in findings)


def test_a_part_out_of_order_is_named(conforming_text: str) -> None:
    goal = (
        "## Goal\n\nKeep a borrowed item longer by renewing its loan online before it is due, and know the new due date at once. [S1]\n\n"
    )
    use_case = variant(conforming_text, (goal, ""), ("## Assumptions\n", goal + "## Assumptions\n"))

    assert located(check_parts(use_case)) == [(PARTS, "Goal")]


def test_an_empty_part_is_named(conforming_text: str) -> None:
    use_case = variant(
        conforming_text, ("- Dates are the library's local dates, so a loan due today can still be renewed today. [S2]\n", "")
    )

    findings = check_parts(use_case)

    assert located(findings) == [(PARTS, "Assumptions")]
    assert "empty" in findings[0].reason


def test_a_part_that_may_be_none_may_hold_none(conforming_text: str) -> None:
    use_case = variant(
        conforming_text, ("- Dates are the library's local dates, so a loan due today can still be renewed today. [S2]\n", "None.\n")
    )

    assert check_parts(use_case) == []


def test_a_required_part_holding_none_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("- **T1** The borrower opens their loans page. [S1]\n", "None.\n"))

    findings = check_parts(use_case)

    assert located(findings) == [(PARTS, "Triggers")]
    assert "never" in findings[0].reason
