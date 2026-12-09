from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.model import LockedModule
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design
from technical_design_checks.utils.checks.made_under import check_made_under
from tests.conftest import located, variant

MADE_UNDER = CheckCode.MADE_UNDER.value
ENTRY = "{module_slug: http-apis, module_uuid: 0eac9242-e9df-499f-bf1b-57ab2243538d, commit: 7d1e2f3a4b5c6d7e8f9011223344556677889900}"
ENGINE = (
    "{engine_slug: example-design, engine_uuid: fa3d9185-91d9-46ee-b13f-a81f9837419d, commit: 3c8e1f0a9b7d6c5e4f3a2b1c0d9e8f7a6b5c4d3e}"
)
UUID = "0eac9242-e9df-499f-bf1b-57ab2243538d"
COMMIT = "7d1e2f3a4b5c6d7e8f9011223344556677889900"
MARK = "ratified: {member_uuid: f1ccf61c-7219-4df9-a761-6c0568a05f09, capability: confirm-technical-design, ratified_on: 2026-12-10}\n"


def test_the_conforming_list_passes_with_and_without_a_lock(conforming_text: str) -> None:
    design = parse_technical_design(conforming_text)

    assert check_made_under(design, None) == []
    assert check_made_under(design, (LockedModule("http-apis", UUID, COMMIT),)) == []


def test_the_engine_alone_passes(conforming_text: str) -> None:
    assert check_made_under(variant(conforming_text, ("\n  - " + ENTRY, "")), None) == []


def test_a_missing_or_repeated_engine_is_reported(conforming_text: str) -> None:
    missing = variant(conforming_text, ("  - " + ENGINE + "\n", ""))
    repeated = variant(conforming_text, ("  - " + ENGINE + "\n", "  - " + ENGINE + "\n  - " + ENGINE + "\n"))

    assert located(check_made_under(missing, None)) == [(MADE_UNDER, "made_under")]
    assert "0 producing engines" in check_made_under(missing, None)[0].reason
    assert located(check_made_under(repeated, None)) == [(MADE_UNDER, "made_under")]


def test_a_malformed_engine_entry_is_reported(conforming_text: str) -> None:
    for old, new, reason in (
        ("engine_slug: example-design", "engine_slug: Example", "engine_slug"),
        ("engine_uuid: fa3d9185-91d9-46ee-b13f-a81f9837419d", "engine_uuid: fa3d", "engine_uuid"),
        ("commit: 3c8e1f0a9b7d6c5e4f3a2b1c0d9e8f7a6b5c4d3e", "commit: 3c8e1f0", "commit"),
    ):
        findings = check_made_under(variant(conforming_text, (ENGINE, ENGINE.replace(old, new))), None)

        assert located(findings) == [(MADE_UNDER, "made_under[0]")]
        assert reason in findings[0].reason


def test_a_missing_or_malformed_list_is_reported(conforming_text: str) -> None:
    missing = variant(conforming_text, ("made_under:\n  - " + ENGINE + "\n  - " + ENTRY + "\n", ""))
    scalar = variant(conforming_text, ("made_under:\n  - " + ENGINE + "\n  - " + ENTRY, "made_under: http-apis"))

    assert located(check_made_under(missing, None)) == [(MADE_UNDER, "made_under")]
    assert located(check_made_under(scalar, None)) == [(MADE_UNDER, "made_under")]


def test_each_malformed_entry_is_reported_with_its_position(conforming_text: str) -> None:
    for old, new, reason in (
        (", commit: " + COMMIT, "", "holds exactly"),
        ("}", ", rev: v1}", "holds exactly"),
        ("module_slug: http-apis", "module_slug: HTTP_APIs", "module_slug"),
        ("module_uuid: " + UUID, "module_uuid: 0EAC9242", "module_uuid"),
        ("commit: " + COMMIT, "commit: 7d1e2f3", "commit"),
        ("commit: " + COMMIT, "commit: 12", "commit"),
    ):
        entry = ENTRY.replace(old, new, 1)
        findings = check_made_under(variant(conforming_text, (ENTRY, entry)), None)

        assert located(findings) == [(MADE_UNDER, "made_under[1]")], entry
        assert reason in findings[0].reason


def test_a_repeated_module_is_reported(conforming_text: str) -> None:
    design = variant(conforming_text, ("\n  - " + ENTRY, "\n  - " + ENTRY + "\n  - " + ENTRY))

    assert located(check_made_under(design, None)) == [(MADE_UNDER, "made_under[2]")]


def test_a_draft_disagreeing_with_the_lock_is_reported(conforming_text: str) -> None:
    design = parse_technical_design(conforming_text)
    other_commit = "0" * 40

    for lock, reason in (
        ((), "does not pin"),
        ((LockedModule("http-apis", UUID, other_commit),), "pins " + other_commit),
        ((LockedModule("web-apis", UUID, COMMIT),), "calls it web-apis"),
    ):
        findings = check_made_under(design, lock)

        assert located(findings) == [(MADE_UNDER, "made_under[1]")]
        assert reason in findings[0].reason


def test_a_confirmed_design_is_a_snapshot_never_compared_with_the_lock(conforming_text: str) -> None:
    design = variant(conforming_text, ("written_on: 2026-12-09\n", "written_on: 2026-12-09\n" + MARK))

    assert check_made_under(design, ()) == []
