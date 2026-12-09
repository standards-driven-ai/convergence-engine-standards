import pytest

from tests.conftest import located, variant
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.flow_links import check_flow_links

FLOW_LINKS = CheckCode.FLOW_LINKS.value
A1_LINKS = "- **Branches from:** step 1\n- **Rejoins at:** step 4\n"


def test_resolved_branch_and_rejoin_points_pass(conforming_text: str) -> None:
    assert check_flow_links(parse_use_case(conforming_text)) == []


@pytest.mark.parametrize(
    ("links", "reason"),
    [
        ("- **Rejoins at:** step 4\n", "no Branches from"),
        ("- **Branches from:** step 1\n", "neither Rejoins at nor Ends"),
        ("- **Branches from:** step 1\n- **Rejoins at:** step 4\n- **Ends:** goal met\n", "more than one"),
        ("- **Branches from:** step 9\n- **Rejoins at:** step 4\n", "no existing trigger or step"),
        ("- **Branches from:** trigger T7\n- **Rejoins at:** step 4\n", "no existing trigger or step"),
        ("- **Branches from:** E9 step 1\n- **Rejoins at:** step 4\n", "no existing trigger or step"),
        ("- **Branches from:** the list\n- **Rejoins at:** step 4\n", "no existing trigger or step"),
        ("- **Branches from:** step 1\n- **Rejoins at:** step 9\n", "no existing step"),
        ("- **Branches from:** step 1\n- **Rejoins at:** trigger T1\n", "no existing step"),
        ("- **Branches from:** step 1\n- **Ends:** goal reached\n", "not `goal met` or `goal not met`"),
        ("- **Branches from:** A1 step 2\n- **Rejoins at:** step 4\n", "one of its own steps"),
    ],
)
def test_a_flow_link_fault_is_named(conforming_text: str, links: str, reason: str) -> None:
    use_case = variant(conforming_text, (A1_LINKS, links))

    findings = check_flow_links(use_case)

    assert located(findings) == [(FLOW_LINKS, "A1")]
    assert reason in findings[0].reason


@pytest.mark.parametrize(
    "point",
    ["trigger T1", "A1 step 2", "step 2"],
)
def test_a_branch_from_any_existing_point_passes(conforming_text: str, point: str) -> None:
    use_case = variant(
        conforming_text,
        (
            "- **Branches from:** step 2\n- **Ends:** goal not met\n\n1. Another borrower",
            f"- **Branches from:** {point}\n- **Ends:** goal not met\n\n1. Another borrower",
        ),
    )

    assert check_flow_links(use_case) == []


def test_a_rejoin_at_another_flows_step_passes(conforming_text: str) -> None:
    use_case = variant(
        conforming_text,
        (
            "- **Branches from:** step 2\n- **Ends:** goal not met\n\n1. Another borrower",
            "- **Branches from:** step 2\n- **Rejoins at:** A1 step 2\n\n1. Another borrower",
        ),
    )

    assert check_flow_links(use_case) == []


def test_a_flow_with_no_steps_is_named(conforming_text: str) -> None:
    use_case = variant(
        conforming_text,
        ("1. The catalogue cannot reach the loan records; it says renewals are unavailable for now and changes no loan. [S1]\n", ""),
    )

    findings = check_flow_links(use_case)

    assert located(findings) == [(FLOW_LINKS, "E4")]
    assert "no steps" in findings[0].reason
