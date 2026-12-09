from pathlib import Path

import pytest
import yaml

from merge_proposal_checks.domain.errors import MergeProposalUnreadableError
from merge_proposal_checks.handlers.cli import main
from merge_proposal_checks.utils.document import parse_result
from merge_proposal_checks.utils.files import read_text
from tests.conftest import DESIGN_WORK_EXAMPLE, NEAR_MISS_EXAMPLE, NEAR_MISS_FINDINGS

NEAR_MISS_FINDING_COUNT = len(yaml.safe_load(NEAR_MISS_FINDINGS.read_text(encoding="utf-8"))["rule_based"])


def test_read_text_refuses_a_missing_file(tmp_path: Path) -> None:
    with pytest.raises(MergeProposalUnreadableError):
        read_text(tmp_path / "absent.yaml")


def test_read_text_refuses_a_file_that_is_not_text(tmp_path: Path) -> None:
    binary = tmp_path / "binary.yaml"
    binary.write_bytes(b"\xff\xfe\x00")

    with pytest.raises(MergeProposalUnreadableError):
        read_text(binary)


@pytest.mark.parametrize("text", ["repository: [unclosed", "- a list\n- of items\n", "just text", ""])
def test_parse_result_refuses_text_that_is_not_one_yaml_mapping(text: str) -> None:
    with pytest.raises(MergeProposalUnreadableError):
        parse_result(text)


def test_parse_result_reads_a_mapping() -> None:
    assert parse_result("state: {status: open}\n") == {"state": {"status": "open"}}


def test_cli_exits_zero_and_prints_nothing_for_a_conforming_result(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(DESIGN_WORK_EXAMPLE)]) == 0
    assert capsys.readouterr().out == ""


def test_cli_prints_each_finding_with_its_check_and_field_and_exits_one(capsys: pytest.CaptureFixture[str]) -> None:
    status = main([str(NEAR_MISS_EXAMPLE)])

    lines = capsys.readouterr().out.splitlines()
    assert status == 1
    assert f"{NEAR_MISS_EXAMPLE}: MERGE_PROPOSAL_VALUES head.commit: is not a full commit hash" in lines
    assert len(lines) == NEAR_MISS_FINDING_COUNT


def test_cli_exits_two_for_an_unreadable_file_and_still_checks_the_rest(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    status = main([str(tmp_path / "absent.yaml"), str(NEAR_MISS_EXAMPLE)])

    captured = capsys.readouterr()
    assert status == 2
    assert "cannot be read as a merge-proposal result" in captured.err
    assert len(captured.out.splitlines()) == NEAR_MISS_FINDING_COUNT


def test_cli_exits_one_when_findings_follow_a_clean_file(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(DESIGN_WORK_EXAMPLE), str(NEAR_MISS_EXAMPLE)]) == 1
