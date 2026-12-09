from tests.conftest import located, variant
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.identifiers import check_identifiers

IDENTIFIERS = CheckCode.IDENTIFIERS.value


def test_well_formed_identifiers_pass(conforming_text: str) -> None:
    assert check_identifiers(parse_use_case(conforming_text)) == []


def test_a_trigger_without_its_identifier_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("- **T1** The borrower", "- The borrower"))

    assert located(check_identifiers(use_case)) == [(IDENTIFIERS, "Triggers")]


def test_a_criterion_heading_out_of_form_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("### AC-2: Renew", "### AC2: Renew"))

    findings = check_identifiers(use_case)

    assert located(findings) == [(IDENTIFIERS, "Acceptance Criteria")]
    assert "AC-{n}" in findings[0].reason


def test_a_flow_heading_out_of_form_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("### E4. Loan records unavailable", "### E4: Loan records unavailable"))

    assert located(check_identifiers(use_case)) == [(IDENTIFIERS, "Error Flows")]


def test_a_source_bullet_out_of_form_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("- **S3** ruling", "- S3 ruling"))

    assert located(check_identifiers(use_case)) == [(IDENTIFIERS, "Sources")]


def test_text_before_the_first_entry_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("## Out of Scope\n", "## Out of Scope\n\nTwo items.\n"))

    assert located(check_identifiers(use_case)) == [(IDENTIFIERS, "Out of Scope")]


def test_a_repeated_identifier_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("### AC-10: Loan", "### AC-9: Loan"))

    assert located(check_identifiers(use_case)) == [(IDENTIFIERS, "AC-9")]


def test_main_flow_steps_with_a_gap_are_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("4. The catalogue confirms", "5. The catalogue confirms"))

    assert located(check_identifiers(use_case)) == [(IDENTIFIERS, "Main Flow")]


def test_a_main_flow_line_that_is_not_a_step_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("4. The catalogue confirms", "- The catalogue confirms"))

    findings = located(check_identifiers(use_case))

    assert (IDENTIFIERS, "Main Flow") in findings


def test_flow_steps_not_numbered_from_one_are_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("2. The catalogue renews every loan", "3. The catalogue renews every loan"))

    assert located(check_identifiers(use_case)) == [(IDENTIFIERS, "A1")]
