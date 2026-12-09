from pathlib import Path

import pytest
import yaml

from tests.conftest import CONFORMING_EXAMPLE, NEAR_MISS_EXAMPLE, NEAR_MISS_FINDINGS
from tests.versions_fixtures import FIRST_UUID, SECOND_UUID, replacing_use_case
from use_case_checks.domain.errors import UseCaseUnreadableError
from use_case_checks.handlers.cli import main
from use_case_checks.services.check_use_case import check_use_case_file
from use_case_checks.utils.files import read_markdown_beside, read_text

NEAR_MISS_FINDING_COUNT = len(yaml.safe_load(NEAR_MISS_FINDINGS.read_text(encoding="utf-8"))["rule_based"])


def test_read_text_refuses_a_missing_file(tmp_path: Path) -> None:
    with pytest.raises(UseCaseUnreadableError):
        read_text(tmp_path / "absent.md")


def test_read_markdown_beside_leaves_out_the_file_itself_and_what_is_not_markdown(tmp_path: Path) -> None:
    (tmp_path / "one.md").write_text("1", encoding="utf-8")
    (tmp_path / "two.md").write_text("2", encoding="utf-8")
    (tmp_path / "notes.txt").write_text("3", encoding="utf-8")
    (tmp_path / "binary.md").write_bytes(b"\xff\xfe\x00")

    assert read_markdown_beside(tmp_path / "one.md") == ((tmp_path / "two.md", "2"),)


def test_a_replacing_use_case_is_checked_against_the_one_beside_it(tmp_path: Path, conforming_text: str) -> None:
    (tmp_path / "renew-a-library-loan.md").write_text(conforming_text, encoding="utf-8")
    (tmp_path / "README.md").write_text("# Not a use case\n", encoding="utf-8")
    second = tmp_path / "renew-a-library-loan-online.md"
    second.write_text(replacing_use_case(conforming_text, SECOND_UUID, "renew-a-library-loan-online", FIRST_UUID), encoding="utf-8")

    assert check_use_case_file(second) == []


def test_a_replacing_use_case_without_the_one_it_replaces_is_named(tmp_path: Path, conforming_text: str) -> None:
    second = tmp_path / "renew-a-library-loan-online.md"
    second.write_text(replacing_use_case(conforming_text, SECOND_UUID, "renew-a-library-loan-online", FIRST_UUID), encoding="utf-8")

    assert [(finding.check.value, finding.at) for finding in check_use_case_file(second)] == [("USE_CASE_VERSIONS", "supersedes")]


def test_cli_exits_zero_and_prints_nothing_for_a_conforming_use_case(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(CONFORMING_EXAMPLE)]) == 0
    assert capsys.readouterr().out == ""


def test_cli_prints_each_finding_with_its_check_and_exits_one(capsys: pytest.CaptureFixture[str]) -> None:
    status = main([str(NEAR_MISS_EXAMPLE)])

    lines = capsys.readouterr().out.splitlines()
    assert status == 1
    assert f"{NEAR_MISS_EXAMPLE}: USE_CASE_SOURCES step 3: names no source" in lines
    assert len(lines) == NEAR_MISS_FINDING_COUNT


def test_cli_exits_two_for_an_unreadable_file_and_still_checks_the_rest(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    status = main([str(tmp_path / "absent.md"), str(NEAR_MISS_EXAMPLE)])

    captured = capsys.readouterr()
    assert status == 2
    assert "cannot be read as a use case" in captured.err
    assert len(captured.out.splitlines()) == NEAR_MISS_FINDING_COUNT


def test_cli_exits_one_when_findings_follow_a_clean_file(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(CONFORMING_EXAMPLE), str(NEAR_MISS_EXAMPLE)]) == 1
