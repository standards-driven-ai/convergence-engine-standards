"""Entry shell for engine-lint: the kernel's check provider API, version 1 (the kernel's artifact-types/registry.md § Module Manifest)."""

from pathlib import Path

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.errors import TechnicalDesignUnreadableError
from technical_design_checks.services.check_technical_design import check_technical_design_file


def check_records(root: str, module_root: str, record_paths: list[str]) -> list[tuple[str, str, str]]:
    """Every rule-based finding on each design; a file that cannot be read as one fails TECHNICAL_DESIGN_PARTS."""
    findings: list[tuple[str, str, str]] = []
    for relative in record_paths:
        try:
            found = check_technical_design_file(Path(root) / relative)
        except TechnicalDesignUnreadableError as error:
            findings.append((str(CheckCode.PARTS), relative, f"cannot be read as a technical design: {error}"))
            continue
        findings.extend((str(finding.check), relative, f"{finding.at}: {finding.reason}") for finding in found)
    return findings
