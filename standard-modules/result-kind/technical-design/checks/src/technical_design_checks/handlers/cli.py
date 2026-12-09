"""Entry shell: `technical-design-check FILE...` prints each finding and exits 0 (none), 1 (findings) or 2 (unreadable)."""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from technical_design_checks.domain.errors import TechnicalDesignUnreadableError
from technical_design_checks.services.check_technical_design import check_technical_design_file

PASSED = 0
FINDINGS = 1
UNREADABLE = 2


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="technical-design-check", description="Run the technical-design definition's rule-based checks.")
    parser.add_argument("files", nargs="+", type=Path, help="technical-design.md files to check, each in its design's folder")
    arguments = parser.parse_args(argv)
    status = PASSED
    for path in arguments.files:
        try:
            findings = check_technical_design_file(path)
        except TechnicalDesignUnreadableError as error:
            print(f"{path}: cannot be read as a technical design: {error}", file=sys.stderr)
            status = UNREADABLE
            continue
        for finding in findings:
            print(f"{path}: {finding.check} {finding.at}: {finding.reason}")
        if findings and status == PASSED:
            status = FINDINGS
    return status
