"""Entry shell: `merge-proposal-check FILE...` prints each finding and exits 0 (none), 1 (findings) or 2 (unreadable)."""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from merge_proposal_checks.domain.errors import MergeProposalUnreadableError
from merge_proposal_checks.services.check_merge_proposal import check_merge_proposal_file

PASSED = 0
FINDINGS = 1
UNREADABLE = 2


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="merge-proposal-check", description="Run the merge-proposal definition's rule-based checks.")
    parser.add_argument("files", nargs="+", type=Path, help="merge-proposal result files to check")
    arguments = parser.parse_args(argv)
    status = PASSED
    for path in arguments.files:
        try:
            findings = check_merge_proposal_file(path)
        except MergeProposalUnreadableError as error:
            print(f"{path}: cannot be read as a merge-proposal result: {error}", file=sys.stderr)
            status = UNREADABLE
            continue
        for finding in findings:
            print(f"{path}: {finding.check} {finding.at}: {finding.reason}")
        if findings and status == PASSED:
            status = FINDINGS
    return status
