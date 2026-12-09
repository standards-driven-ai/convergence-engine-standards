"""The engine-lint adapter: the kernel's check provider API, version 1, over the module's own examples."""

from pathlib import Path

import yaml

from tests.conftest import CONFORMING_EXAMPLE, NEAR_MISS_EXAMPLE, NEAR_MISS_FINDINGS
from use_case_checks.handlers.engine_lint import check_records


def test_the_conforming_example_has_no_findings() -> None:
    root = CONFORMING_EXAMPLE.parent
    assert check_records(root=str(root), module_root=str(root), record_paths=[CONFORMING_EXAMPLE.name]) == []


def test_the_near_miss_reports_exactly_its_expected_findings_against_its_path() -> None:
    root = NEAR_MISS_EXAMPLE.parent
    found = check_records(root=str(root), module_root=str(root), record_paths=[NEAR_MISS_EXAMPLE.name])
    expected = yaml.safe_load(NEAR_MISS_FINDINGS.read_text(encoding="utf-8"))["rule_based"]
    assert sorted((check_id, message.split(":")[0]) for check_id, _, message in found) == sorted(
        (entry["check"], entry["at"]) for entry in expected
    )
    assert {path for _, path, _ in found} == {NEAR_MISS_EXAMPLE.name}


def test_an_unreadable_file_is_reported_under_the_parts_check(tmp_path: Path) -> None:
    (tmp_path / "broken.md").write_text("no header here\n", encoding="utf-8")
    ((check_id, path, message),) = check_records(root=str(tmp_path), module_root=str(tmp_path), record_paths=["broken.md"])
    assert (check_id, path) == ("USE_CASE_PARTS", "broken.md")
    assert message.startswith("cannot be read as a use case")


def test_no_records_no_findings(tmp_path: Path) -> None:
    assert check_records(root=str(tmp_path), module_root=str(tmp_path), record_paths=[]) == []
