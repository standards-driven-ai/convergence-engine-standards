import pytest

from tests.conftest import located, variant
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.criterion_form import check_criterion_form

CRITERION_FORM = CheckCode.CRITERION_FORM.value
AC_3 = (
    "- **Given** a loan that can be renewed\n- **When** the borrower renews it\n- **Then** its due date becomes 21 days after today\n"
    "- **Not** the due date of any other loan changes\n- **Covers:** Main\n- **Sources:** S2\n"
)


def test_well_formed_criteria_pass(conforming_text: str) -> None:
    assert check_criterion_form(parse_use_case(conforming_text)) == []


def test_a_criterion_without_a_not_line_passes(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("- **Not** the due date of any other loan changes\n", ""))

    assert check_criterion_form(use_case) == []


@pytest.mark.parametrize("extra_nots", [1, 2])
def test_a_criterion_with_several_not_lines_passes(conforming_text: str, extra_nots: int) -> None:
    extra = "".join(f"- **Not** fine number {n} is charged\n" for n in range(1, extra_nots + 1))
    not_line = "- **Not** the due date of any other loan changes\n"
    use_case = variant(conforming_text, (AC_3, AC_3.replace(not_line, not_line + extra)))

    assert [entry.values_of("Not") for entry in use_case.entries("Acceptance Criteria") if entry.identifier == "AC-3"] == [
        ("the due date of any other loan changes", *(f"fine number {n} is charged" for n in range(1, extra_nots + 1)))
    ]
    assert check_criterion_form(use_case) == []


@pytest.mark.parametrize(
    ("old", "new", "reason"),
    [
        ("- **Given** a loan that can be renewed\n", "", "lacks Given"),
        ("- **When** the borrower renews it\n", "", "lacks When"),
        ("- **Then** its due date becomes 21 days after today\n", "", "lacks Then"),
        ("- **Covers:** Main\n- **Sources:** S2\n", "- **Sources:** S2\n", "lacks Covers"),
        ("- **Covers:** Main\n- **Sources:** S2\n", "- **Covers:** Main\n", "lacks Sources"),
        ("- **When** the borrower renews it\n", "- **When** the borrower renews it\n- **When** it is due\n", "When more than once"),
        (
            "- **Not** the due date of any other loan changes\n- **Covers:** Main\n",
            "- **Covers:** Main\n- **Not** the due date of any other loan changes\n",
            "out of order",
        ),
        (
            "- **Then** its due date becomes 21 days after today\n- **Not** the due date of any other loan changes\n",
            "- **Not** the due date of any other loan changes\n- **Then** its due date becomes 21 days after today\n",
            "out of order",
        ),
        (
            "- **Not** the due date of any other loan changes\n- **Covers:** Main\n",
            "- **Not** the due date of any other loan changes\n- **Covers:** Main\n- **Not** a fine is charged\n",
            "out of order",
        ),
        (
            "- **Given** a loan that can be renewed\n- **When** the borrower renews it\n",
            "- **When** the borrower renews it\n- **Given** a loan that can be renewed\n",
            "out of order",
        ),
    ],
)
def test_an_acceptance_criterion_out_of_form_is_named(conforming_text: str, old: str, new: str, reason: str) -> None:
    use_case = variant(conforming_text, (AC_3, AC_3.replace(old, new)))

    findings = check_criterion_form(use_case)

    assert located(findings) == [(CRITERION_FORM, "AC-3")]
    assert reason in findings[0].reason


@pytest.mark.parametrize("label", ["Given", "When", "Then", "Sources"])
def test_a_quality_criterion_lacking_a_line_is_named(conforming_text: str, label: str) -> None:
    qc_1 = (
        "- **Given** the catalogue under its usual daily load\n- **When** borrowers renew loans\n"
        "- **Then** the new due date is shown within 2 seconds for at least 95 of every 100 renewals\n- **Sources:** S1\n"
    )
    kept = "".join(line + "\n" for line in qc_1.splitlines() if not line.startswith(f"- **{label}"))
    use_case = variant(conforming_text, (qc_1, kept))

    findings = check_criterion_form(use_case)

    assert located(findings) == [(CRITERION_FORM, "QC-1")]
    assert label in findings[0].reason
