from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design
from technical_design_checks.utils.checks.versions import check_versions
from tests.conftest import changed

VERSIONS = CheckCode.VERSIONS.value
FIRST_UUID = "c9915949-bc54-4a3b-9f0a-c3f24e5cc43e"
SECOND_UUID = "f1ccf61c-7219-4df9-a761-6c0568a05f09"


def later(text: str, slug: str = "library-catalogue-system-v2", product: str = "library-catalogue") -> str:
    supersedes = f'supersedes:\n  - {{record_kind: technical_design, record_uuid: {FIRST_UUID}, record_title: "Library Catalogue"}}\n'
    return changed(
        text,
        (f"technical_design_uuid: {FIRST_UUID}", f"technical_design_uuid: {SECOND_UUID}"),
        ("technical_design_slug: library-catalogue-system", f"technical_design_slug: {slug}"),
        ("product_slug: library-catalogue", f"product_slug: {product}"),
        ("written_on: 2026-12-09\n", "written_on: 2026-12-10\n" + supersedes),
    )


def test_a_first_version_has_nothing_to_check(conforming_text: str) -> None:
    assert check_versions(parse_technical_design(conforming_text), (), None) == []


def test_a_second_version_with_the_right_slug_and_product_passes(conforming_text: str) -> None:
    first = parse_technical_design(conforming_text)

    assert check_versions(parse_technical_design(later(conforming_text)), (first,), None) == []


def test_a_wrong_slug_and_a_changed_product_are_reported(conforming_text: str) -> None:
    first = parse_technical_design(conforming_text)

    findings = check_versions(parse_technical_design(later(conforming_text, "library-system-2", "library-app")), (first,), None)

    assert [(finding.check.value, finding.at) for finding in findings] == [(VERSIONS, "technical_design_slug"), (VERSIONS, "product_slug")]
    assert "`library-catalogue-system-v2`" in findings[0].reason


def test_a_predecessor_not_found_is_reported(conforming_text: str) -> None:
    findings = check_versions(parse_technical_design(later(conforming_text)), (), FIRST_UUID)

    assert [(finding.check.value, finding.at) for finding in findings] == [(VERSIONS, "supersedes")]
    assert FIRST_UUID in findings[0].reason


THIRD_UUID = "5037b601-7862-466e-ae99-4fa4a6cd6d0d"


def third(text: str, slug: str) -> str:
    return changed(
        later(text),
        (f"technical_design_uuid: {SECOND_UUID}", f"technical_design_uuid: {THIRD_UUID}"),
        ("technical_design_slug: library-catalogue-system-v2", f"technical_design_slug: {slug}"),
        (f"record_uuid: {FIRST_UUID}", f"record_uuid: {SECOND_UUID}"),
    )


def test_a_third_version_counts_from_the_first_version_slug(conforming_text: str) -> None:
    first = parse_technical_design(conforming_text)
    second = parse_technical_design(later(conforming_text))

    passing = check_versions(parse_technical_design(third(conforming_text, "library-catalogue-system-v3")), (second, first), None)
    failing = check_versions(parse_technical_design(third(conforming_text, "library-catalogue-system-v2-v2")), (second, first), None)

    assert passing == []
    assert [(finding.check.value, finding.at) for finding in failing] == [(VERSIONS, "technical_design_slug")]
    assert "`library-catalogue-system-v3`" in failing[0].reason


def test_a_supersession_cycle_is_reported_as_a_cycle(conforming_text: str) -> None:
    first = parse_technical_design(conforming_text)

    findings = check_versions(parse_technical_design(later(conforming_text)), (first,), SECOND_UUID)

    assert [(finding.check.value, finding.at) for finding in findings] == [(VERSIONS, "supersedes")]
    assert "cycle" in findings[0].reason
