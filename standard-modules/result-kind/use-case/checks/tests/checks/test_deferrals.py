import pytest

from tests.conftest import located, variant
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.deferrals import check_deferrals

DEFERRALS = CheckCode.DEFERRALS.value
TARGET = (
    "- **Target:** The borrower pays outstanding fines from the loans page, so a block on renewing can be lifted without visiting a desk.\n"
)


def test_complete_deferrals_pass(conforming_text: str) -> None:
    assert check_deferrals(parse_use_case(conforming_text)) == []


@pytest.mark.parametrize(
    "line",
    [
        TARGET,
        "- **Reopens when:** The library adopts a payment provider.\n",
        "- **Gap meanwhile:** A borrower blocked by fines pays at a desk, then renews (E3).\n",
    ],
)
def test_a_deferral_lacking_a_line_is_named(conforming_text: str, line: str) -> None:
    use_case = variant(conforming_text, (line, ""))

    findings = check_deferrals(use_case)

    assert located(findings) == [(DEFERRALS, "OS-1")]
    assert line.split("**")[1].rstrip(":") in findings[0].reason


def test_a_deferral_lacking_sources_is_named(conforming_text: str) -> None:
    use_case = variant(
        conforming_text,
        (
            "- **Gap meanwhile:** A borrower blocked by fines pays at a desk, then renews (E3).\n- **Sources:** S1\n",
            "- **Gap meanwhile:** A borrower blocked by fines pays at a desk, then renews (E3).\n",
        ),
    )

    assert located(check_deferrals(use_case)) == [(DEFERRALS, "OS-1")]


def test_covered_by_does_not_stand_in_for_the_required_lines(conforming_text: str) -> None:
    lines = (
        TARGET + "- **Reopens when:** The library adopts a payment provider.\n"
        "- **Gap meanwhile:** A borrower blocked by fines pays at a desk, then renews (E3).\n"
    )
    use_case = variant(conforming_text, (lines, "- **Covered by:** the library's payments backlog.\n"))

    findings = check_deferrals(use_case)

    assert located(findings) == [(DEFERRALS, "OS-1")]
    assert findings[0].reason == "lacks Target, Reopens when, Gap meanwhile"
