"""The service over a design at its home, with its folder, lock and earlier versions; and the command line."""

import shutil
from pathlib import Path

import pytest

from technical_design_checks.domain.errors import TechnicalDesignUnreadableError
from technical_design_checks.handlers.cli import FINDINGS, PASSED, UNREADABLE, main
from technical_design_checks.services.check_technical_design import check_technical_design_file
from technical_design_checks.utils.files import list_folder_files, read_designs_beside, read_nearest_lock, read_text
from tests.conftest import CONFORMING_EXAMPLE, DESIGNS, NEAR_MISS_EXAMPLE, changed, located

LOCK = """modules:
- {module_slug: http-apis, module_uuid: 0eac9242-e9df-499f-bf1b-57ab2243538d, commit: %s}
"""
PINNED = "7d1e2f3a4b5c6d7e8f9011223344556677889900"
FIRST_UUID = "c9915949-bc54-4a3b-9f0a-c3f24e5cc43e"


def test_a_design_at_its_home_passes(design_path: Path) -> None:
    assert check_technical_design_file(design_path) == []


def test_a_file_added_to_the_folder_is_found(design_path: Path) -> None:
    (design_path.parent / "events").mkdir()
    (design_path.parent / "events" / "events.md").write_text("# Events\n", encoding="utf-8")
    (design_path.parent / ".DS_Store").write_text("", encoding="utf-8")

    assert located(check_technical_design_file(design_path)) == [("TECHNICAL_DESIGN_OWNED_FILES", "events/events.md")]


def test_the_lock_where_the_design_sits_is_read(workspace: Path, design_path: Path) -> None:
    (workspace / "selected-modules.lock").write_text(LOCK % PINNED, encoding="utf-8")
    assert check_technical_design_file(design_path) == []

    (workspace / "selected-modules.lock").write_text(LOCK % ("1" * 40), encoding="utf-8")
    assert located(check_technical_design_file(design_path)) == [("TECHNICAL_DESIGN_MADE_UNDER", "made_under[0]")]


def test_a_lock_that_cannot_be_read_compares_nothing(workspace: Path, design_path: Path) -> None:
    for text in ("modules: [", "modules: none\n", "- a list\n"):
        (workspace / "selected-modules.lock").write_text(text, encoding="utf-8")
        assert check_technical_design_file(design_path) == [], text


def test_the_search_for_a_lock_stops_at_the_repository(workspace: Path, design_path: Path) -> None:
    assert read_nearest_lock(design_path) is None
    (workspace.parent / "selected-modules.lock").write_text(LOCK % ("1" * 40), encoding="utf-8")
    try:
        assert read_nearest_lock(design_path) is None
    finally:
        (workspace.parent / "selected-modules.lock").unlink()


def test_a_later_version_finds_its_predecessor_beside_it(workspace: Path, design_path: Path) -> None:
    second = workspace / DESIGNS / "library-catalogue-system-v2"
    shutil.copytree(design_path.parent, second)
    record = second / "technical-design.md"
    text = record.read_text(encoding="utf-8").replace("library-catalogue-system", "library-catalogue-system-v2")
    supersedes = f'supersedes:\n  - {{record_kind: technical_design, record_uuid: {FIRST_UUID}, record_title: "Library Catalogue"}}\n'
    record.write_text(
        changed(
            text,
            (f"technical_design_uuid: {FIRST_UUID}", "technical_design_uuid: f1ccf61c-7219-4df9-a761-6c0568a05f09"),
            ("written_on: 2026-12-09\n", "written_on: 2026-12-10\n" + supersedes),
        ),
        encoding="utf-8",
    )
    (workspace / DESIGNS / "broken").mkdir()
    (workspace / DESIGNS / "broken" / "technical-design.md").write_text("no header\n", encoding="utf-8")

    assert check_technical_design_file(record) == []

    shutil.rmtree(design_path.parent)
    assert located(check_technical_design_file(record)) == [("TECHNICAL_DESIGN_VERSIONS", "supersedes")]


def test_reading_beside_skips_the_design_itself_and_unreadable_files(design_path: Path) -> None:
    other = design_path.parent.parent / "other"
    other.mkdir()
    (other / "technical-design.md").write_bytes(b"\xff\xfe")

    assert read_designs_beside(design_path) == ()


def test_listing_leaves_out_the_record_and_hidden_files(design_path: Path) -> None:
    (design_path.parent / ".hidden").mkdir()
    (design_path.parent / ".hidden" / "notes.md").write_text("x", encoding="utf-8")

    assert list_folder_files(design_path) == ("contracts/loans.v1.openapi.yaml", "test-specifications/unit-loans.md")


def test_an_unreadable_file_raises(tmp_path: Path) -> None:
    with pytest.raises(TechnicalDesignUnreadableError):
        read_text(tmp_path / "missing.md")


def test_the_command_line_exits_by_outcome(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    broken = tmp_path / "technical-design.md"
    broken.write_text("no header\n", encoding="utf-8")

    assert main([str(CONFORMING_EXAMPLE)]) == PASSED
    assert main([str(NEAR_MISS_EXAMPLE), str(CONFORMING_EXAMPLE)]) == FINDINGS
    assert main([str(broken), str(NEAR_MISS_EXAMPLE)]) == UNREADABLE
    output = capsys.readouterr()
    assert "TECHNICAL_DESIGN_OPEN_QUESTIONS Q-1: lacks Proposal" in output.out
    assert "cannot be read as a technical design" in output.err
