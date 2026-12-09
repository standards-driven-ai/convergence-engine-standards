from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design
from technical_design_checks.utils.checks.entries import check_deferrals, check_open_questions
from tests.conftest import located, variant

DEFERRALS = CheckCode.DEFERRALS.value
QUESTIONS = CheckCode.OPEN_QUESTIONS.value
GAP = "- **Gap meanwhile:** A borrower checks the loans page for due dates.\n"
TRIGGER = "- **Reopens when:** The library adopts a way to send messages to borrowers.\n"
QUESTION = (
    "### Q-1: Does a renewal also publish an event for other services?\n\n"
    "- **Affects:** 7, 15\n"
    "- **Proposal:** No event until a second service needs one.\n"
    "- **Settles it:** The member who owns the catalogue.\n"
)
NO_QUESTIONS = ("## 14. Open Questions\n\nNone.\n", f"## 14. Open Questions\n\n{QUESTION}")


def test_the_conforming_deferral_and_no_questions_pass(conforming_text: str) -> None:
    design = parse_technical_design(conforming_text)

    assert check_deferrals(design) == []
    assert check_open_questions(design) == []


def test_a_well_formed_question_passes(conforming_text: str) -> None:
    assert check_open_questions(variant(conforming_text, NO_QUESTIONS)) == []


def test_a_deferral_lacking_a_field_is_reported(conforming_text: str) -> None:
    findings = check_deferrals(variant(conforming_text, (GAP, "")))

    assert located(findings) == [(DEFERRALS, "DS-1")]
    assert findings[0].reason == "lacks Gap meanwhile"


def test_a_repeated_field_and_fields_out_of_order_are_reported(conforming_text: str) -> None:
    repeated = check_deferrals(variant(conforming_text, (GAP, GAP + GAP)))
    reordered = check_deferrals(variant(conforming_text, (TRIGGER + GAP, GAP + TRIGGER)))

    assert [finding.reason for finding in repeated] == ["holds Gap meanwhile more than once"]
    assert located(reordered) == [(DEFERRALS, "DS-1")]
    assert "out of order" in reordered[0].reason


def test_a_heading_of_the_wrong_form_and_a_repeated_identifier_are_reported(conforming_text: str) -> None:
    wrong = check_deferrals(variant(conforming_text, ("### DS-1: Renewal reminders", "### Renewal reminders")))
    deferral = (
        "### DS-1: Renewal reminders\n\n- **Target:** A borrower is told two days before a loan is due, with a link that renews it.\n"
    )
    repeated = check_deferrals(variant(conforming_text, (deferral, f"{deferral}{TRIGGER}{GAP}\n{deferral}")))

    assert located(wrong) == [(DEFERRALS, "### Renewal reminders")]
    assert located(repeated) == [(DEFERRALS, "DS-1")]
    assert repeated[0].reason == "repeats an identifier"


def test_a_listing_part_with_prose_but_no_entry_is_reported(conforming_text: str) -> None:
    findings = check_open_questions(
        variant(conforming_text, ("## 14. Open Questions\n\nNone.\n", "## 14. Open Questions\n\nNothing open.\n"))
    )

    assert located(findings) == [(QUESTIONS, "14. Open Questions")]


def test_a_question_lacking_its_proposal_is_reported(conforming_text: str) -> None:
    findings = check_open_questions(
        variant(conforming_text, NO_QUESTIONS, ("- **Proposal:** No event until a second service needs one.\n", ""))
    )

    assert located(findings) == [(QUESTIONS, "Q-1")]
    assert findings[0].reason == "lacks Proposal"


def test_a_question_affecting_nothing_is_reported(conforming_text: str) -> None:
    findings = check_open_questions(variant(conforming_text, NO_QUESTIONS, ("- **Affects:** 7, 15", "- **Affects:** None")))

    assert located(findings) == [(QUESTIONS, "Q-1")]
    assert "Affects holds `None`" in findings[0].reason


def test_a_missing_or_not_applicable_part_is_left_to_the_parts_check(conforming_text: str) -> None:
    missing = variant(conforming_text, ("## 14. Open Questions\n\nNone.\n\n", ""))
    not_applicable = variant(conforming_text, ("## 14. Open Questions\n\nNone.\n", "## 14. Open Questions\n\nNot applicable: none.\n"))

    assert check_open_questions(missing) == []
    assert located(check_open_questions(not_applicable)) == [(QUESTIONS, "14. Open Questions")]
