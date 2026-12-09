from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design
from technical_design_checks.utils.checks.parts import check_parts
from tests.conftest import located, variant

PARTS = CheckCode.PARTS.value
GLOSSARY = "## 24. Glossary\n\n- **Renewal:** extending a loan's due date to 21 days after today.\n\n"


def test_every_part_present_once_in_order_passes(conforming_text: str) -> None:
    assert check_parts(parse_technical_design(conforming_text)) == []


def test_a_missing_part_is_named(conforming_text: str) -> None:
    assert located(check_parts(variant(conforming_text, (GLOSSARY, "")))) == [(PARTS, "24. Glossary")]


def test_a_section_that_is_not_a_part_is_named(conforming_text: str) -> None:
    design = variant(conforming_text, ("## 25. Stack\n", "## Facets in Force\n\nNone.\n\n## 25. Stack\n"))

    assert located(check_parts(design)) == [(PARTS, "Facets in Force")]


def test_a_repeated_part_is_named(conforming_text: str) -> None:
    design = variant(conforming_text, ("## 25. Stack\n", "## 22. Design Choices\n\nNone.\n\n## 25. Stack\n"))

    findings = check_parts(design)

    assert (PARTS, "22. Design Choices") in located(findings)
    assert any("more than once" in finding.reason for finding in findings)


def test_a_part_out_of_order_is_named(conforming_text: str) -> None:
    design = variant(conforming_text, (GLOSSARY, ""), ("## 23. Risks", GLOSSARY + "## 23. Risks"))

    assert located(check_parts(design)) == [(PARTS, "23. Risks and Accepted Debt")]


def test_an_empty_part_is_named(conforming_text: str) -> None:
    design = variant(conforming_text, ("- **Renewal:** extending a loan's due date to 21 days after today.\n", ""))

    findings = check_parts(design)

    assert located(findings) == [(PARTS, "24. Glossary")]
    assert "is empty" in findings[0].reason


def test_none_in_a_part_that_lists_items_passes_and_elsewhere_fails(conforming_text: str) -> None:
    design = variant(conforming_text, ("- **Renewal:** extending a loan's due date to 21 days after today.\n", "None.\n"))

    findings = check_parts(design)

    assert located(findings) == [(PARTS, "24. Glossary")]
    assert "may not hold `None.`" in findings[0].reason


def test_not_applicable_with_a_reason_passes(conforming_text: str) -> None:
    design = variant(
        conforming_text,
        ("- **Renewal:** extending a loan's due date to 21 days after today.\n", "Not applicable: the design uses no term of its own.\n"),
    )

    assert check_parts(design) == []


def test_not_applicable_without_a_reason_is_named(conforming_text: str) -> None:
    for written in ("Not applicable.", "Not applicable:", "Not applicable: ", "Not applicable"):
        design = variant(conforming_text, ("Not applicable: the design changes no persisted data.", written))

        findings = check_parts(design)

        assert located(findings) == [(PARTS, "11. Migration Plan")], written
        assert "without a reason" in findings[0].reason


def test_the_stack_and_listing_parts_always_apply(conforming_text: str) -> None:
    stack = (
        "As the library catalogue's first design recorded it: a function platform for the endpoint and the circulation system's "
        "interface for loan records; this design adds no layer."
    )
    design = variant(
        conforming_text,
        (stack, "Not applicable: the first design holds it."),
        ("## 14. Open Questions\n\nNone.", "## 14. Open Questions\n\nNot applicable: nothing is open."),
    )

    findings = check_parts(design)

    assert located(findings) == [(PARTS, "14. Open Questions"), (PARTS, "25. Stack")]
    assert all("never stated as not applicable" in finding.reason for finding in findings)
