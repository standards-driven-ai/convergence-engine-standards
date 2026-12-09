from tests.conftest import located, variant
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.flow_coverage import check_flow_coverage

FLOW_COVERAGE = CheckCode.FLOW_COVERAGE.value


def test_every_flow_covered_passes(conforming_text: str) -> None:
    assert check_flow_coverage(parse_use_case(conforming_text)) == []


def test_an_uncovered_error_flow_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("- **Covers:** E4\n", "- **Covers:** Main\n"))

    assert located(check_flow_coverage(use_case)) == [(FLOW_COVERAGE, "E4")]


def test_an_uncovered_main_flow_is_named(conforming_text: str) -> None:
    text = conforming_text.replace("- **Covers:** Main\n", "- **Covers:** E4\n").replace("- **Covers:** Main, ", "- **Covers:** ")

    use_case = parse_use_case(text)

    assert located(check_flow_coverage(use_case)) == [(FLOW_COVERAGE, "Main")]


def test_a_covers_entry_naming_no_flow_is_named(conforming_text: str) -> None:
    use_case = variant(conforming_text, ("- **Covers:** E4\n", "- **Covers:** E4, E5\n"))

    findings = check_flow_coverage(use_case)

    assert located(findings) == [(FLOW_COVERAGE, "AC-10")]
    assert "E5" in findings[0].reason
