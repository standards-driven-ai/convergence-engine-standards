import pytest

from tests.conftest import located, variant
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.constraints import check_constraints

CONSTRAINTS = CheckCode.CONSTRAINTS.value
CONSTRAINT = (
    "- **Constraint:** A renewal changes the due date in the library's existing loan records, never in a copy kept by the catalogue.\n"
)
REASON = "- **Reason:** The desks and the self-service machines read the loan records, so a copy could show them a different due date.\n"


def test_a_well_formed_constraint_passes(conforming_text: str) -> None:
    assert check_constraints(parse_use_case(conforming_text)) == []


def test_no_constraints_passes(conforming_text: str) -> None:
    body = conforming_text.split("## Constraints\n", 1)[1].split("## Out of Scope", 1)[0]
    use_case = variant(conforming_text, (body, "\nNone.\n\n"))

    assert check_constraints(use_case) == []


@pytest.mark.parametrize(
    ("old", "new", "reason"),
    [
        (CONSTRAINT, "", "lacks Constraint"),
        (REASON, "", "lacks Reason"),
        (REASON + "- **Sources:** S1\n", REASON, "lacks Sources"),
        (REASON, REASON + REASON, "Reason more than once"),
        (CONSTRAINT + REASON, REASON + CONSTRAINT, "out of order"),
    ],
)
def test_a_constraint_out_of_form_is_named(conforming_text: str, old: str, new: str, reason: str) -> None:
    use_case = variant(conforming_text, (old, new))

    findings = check_constraints(use_case)

    assert located(findings) == [(CONSTRAINTS, "C-1")]
    assert reason in findings[0].reason
