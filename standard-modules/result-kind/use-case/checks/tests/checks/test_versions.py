from tests.conftest import changed, located
from tests.versions_fixtures import FIRST_UUID, SECOND_UUID, THIRD_UUID, later_version
from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.model import SupersessionChain
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.checks.versions import check_versions

VERSIONS = CheckCode.VERSIONS.value
NO_CHAIN = SupersessionChain((), None)


def test_a_first_version_has_nothing_to_check(conforming_text: str) -> None:
    assert check_versions(parse_use_case(conforming_text), NO_CHAIN) == []


def test_a_second_version_with_the_v2_slug_and_unchanged_criteria_passes(conforming_text: str) -> None:
    first = parse_use_case(conforming_text)
    second = parse_use_case(later_version(conforming_text, SECOND_UUID, "renew-a-library-loan-v2", FIRST_UUID))

    assert check_versions(second, SupersessionChain((first,), None)) == []


def test_a_third_version_counts_the_whole_chain(conforming_text: str) -> None:
    first = parse_use_case(conforming_text)
    second = parse_use_case(later_version(conforming_text, SECOND_UUID, "renew-a-library-loan-v2", FIRST_UUID))
    third_text = later_version(conforming_text, THIRD_UUID, "renew-a-library-loan-v3", SECOND_UUID)

    assert check_versions(parse_use_case(third_text), SupersessionChain((second, first), None)) == []


def test_a_slug_without_the_next_version_number_is_named(conforming_text: str) -> None:
    first = parse_use_case(conforming_text)
    second = parse_use_case(later_version(conforming_text, SECOND_UUID, "renew-a-library-loan-v3", FIRST_UUID))

    findings = check_versions(second, SupersessionChain((first,), None))

    assert located(findings) == [(VERSIONS, "use_case_slug")]
    assert "renew-a-library-loan-v2" in findings[0].reason


def test_a_shared_criterion_number_with_a_different_short_name_is_named(conforming_text: str) -> None:
    first = parse_use_case(conforming_text)
    second_text = changed(
        later_version(conforming_text, SECOND_UUID, "renew-a-library-loan-v2", FIRST_UUID),
        ("### AC-3: Renewing extends the loan to 21 days after today", "### AC-3: Renewing extends the loan to 14 days after today"),
    )

    findings = check_versions(parse_use_case(second_text), SupersessionChain((first,), None))

    assert located(findings) == [(VERSIONS, "AC-3")]


def test_a_new_criterion_reusing_a_dropped_number_is_named(conforming_text: str) -> None:
    first = parse_use_case(conforming_text)
    second_text = changed(
        later_version(conforming_text, SECOND_UUID, "renew-a-library-loan-v2", FIRST_UUID),
        ("### QC-2: No accessibility violations", "### QC-2: Works offline"),
    )

    findings = check_versions(parse_use_case(second_text), SupersessionChain((first,), None))

    assert located(findings) == [(VERSIONS, "QC-2")]


def test_a_new_criterion_taking_an_unused_number_passes(conforming_text: str) -> None:
    first = parse_use_case(conforming_text)
    second_text = changed(
        later_version(conforming_text, SECOND_UUID, "renew-a-library-loan-v2", FIRST_UUID),
        ("### QC-2: No accessibility violations", "### QC-3: No accessibility violations under WCAG 2.2"),
    )

    assert check_versions(parse_use_case(second_text), SupersessionChain((first,), None)) == []


def test_a_predecessor_not_found_is_named(conforming_text: str) -> None:
    second = parse_use_case(later_version(conforming_text, SECOND_UUID, "renew-a-library-loan-v2", FIRST_UUID))

    findings = check_versions(second, SupersessionChain((), FIRST_UUID))

    assert located(findings) == [(VERSIONS, "supersedes")]
    assert FIRST_UUID in findings[0].reason


def test_an_earlier_criterion_heading_out_of_form_is_not_a_number_used(conforming_text: str) -> None:
    first = parse_use_case(changed(conforming_text, ("### QC-2: No accessibility violations", "### QC2: No accessibility violations")))
    second = parse_use_case(later_version(conforming_text, SECOND_UUID, "renew-a-library-loan-v2", FIRST_UUID))

    assert check_versions(second, SupersessionChain((first,), None)) == []
