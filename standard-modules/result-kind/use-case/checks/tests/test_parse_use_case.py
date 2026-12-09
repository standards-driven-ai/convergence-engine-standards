from tests.conftest import ADD_A_BLOCKING_QUESTION, variant
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case


def test_parses_every_part_of_the_conforming_example(conforming_text: str) -> None:
    use_case = parse_use_case(conforming_text)

    assert use_case.header.use_case_slug == "renew-a-library-loan"
    assert [step.number for step in use_case.main_steps] == [1, 2, 3, 4]
    assert [flow.identifier for flow in use_case.flows] == ["A1", "E1", "E2", "E3", "E4"]
    assert [entry.identifier for entry in use_case.entries("Constraints")] == ["C-1"]
    assert use_case.flows[0].values_of("Rejoins at") == ("step 4",)
    assert use_case.entries("Acceptance Criteria")[2].short_name == "Renewing extends the loan to 21 days after today"


def test_a_part_holding_none_has_nothing_else(conforming_text: str) -> None:
    use_case = variant(
        conforming_text, ("- Dates are the library's local dates, so a loan due today can still be renewed today. [S2]\n", "None.\n")
    )

    assumptions = use_case.part("Assumptions")

    assert assumptions is not None
    assert (assumptions.holds_none, assumptions.is_empty, assumptions.bullets) == (True, False, ())


def test_only_the_first_of_a_repeated_part_is_read(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("## Sources\n", "## Constraints\n\nNone.\n\n## Sources\n"))

    constraints = use_case.part("Constraints")

    assert constraints is not None
    assert not constraints.holds_none
    assert use_case.section_names.count("Constraints") == 2


def test_citeable_identifiers_cover_every_kind(conforming_text: str) -> None:
    identifiers = variant(conforming_text, ADD_A_BLOCKING_QUESTION).citeable_identifiers()

    assert {"T1", "step 4", "A1", "A1 step 2", "E4 step 1", "AC-10", "QC-2", "C-1", "OS-2", "Q-1"} <= identifiers
    assert "step 5" not in identifiers
