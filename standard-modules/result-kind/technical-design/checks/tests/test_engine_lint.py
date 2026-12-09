"""The engine-lint adapter: the kernel's check provider API, version 1, over the module's own examples."""

from pathlib import Path

import yaml

from technical_design_checks.handlers.engine_lint import check_records
from tests.conftest import CONFORMING_EXAMPLE, MODULE_ROOT, NEAR_MISS_EXAMPLE, NEAR_MISS_FINDINGS


def _relative(path: Path) -> str:
    return path.relative_to(MODULE_ROOT).as_posix()


def test_the_conforming_example_has_no_findings() -> None:
    assert check_records(root=str(MODULE_ROOT), module_root=str(MODULE_ROOT), record_paths=[_relative(CONFORMING_EXAMPLE)]) == []


def test_the_near_miss_reports_exactly_its_expected_findings_against_its_path() -> None:
    found = check_records(root=str(MODULE_ROOT), module_root=str(MODULE_ROOT), record_paths=[_relative(NEAR_MISS_EXAMPLE)])
    expected = yaml.safe_load(NEAR_MISS_FINDINGS.read_text(encoding="utf-8"))["rule_based"]

    assert sorted((check_id, message.split(": ")[0]) for check_id, _, message in found) == sorted(
        (entry["check"], entry["at"]) for entry in expected
    )
    assert {path for _, path, _ in found} == {_relative(NEAR_MISS_EXAMPLE)}


def test_an_unreadable_file_is_reported_under_the_parts_check(tmp_path: Path) -> None:
    (tmp_path / "technical-design.md").write_text("no header here\n", encoding="utf-8")

    ((check_id, path, message),) = check_records(root=str(tmp_path), module_root=str(tmp_path), record_paths=["technical-design.md"])

    assert (check_id, path) == ("TECHNICAL_DESIGN_PARTS", "technical-design.md")
    assert message.startswith("cannot be read as a technical design")


def test_no_records_no_findings(tmp_path: Path) -> None:
    assert check_records(root=str(tmp_path), module_root=str(tmp_path), record_paths=[]) == []
