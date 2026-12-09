"""TECHNICAL_DESIGN_INPUTS: Inputs names each use case the header says the design realizes, each cited with a read point."""

from typing import Any

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.model import Finding, TechnicalDesign
from technical_design_checks.domain.vocabulary import INPUTS, NOT_APPLICABLE, READ_POINT_KEYS, UUID_TEXT

REALIZED_USE_CASES = "realized_use_cases"


def check_inputs(design: TechnicalDesign) -> list[Finding]:
    inputs = design.part(INPUTS)
    if inputs is None or inputs.is_empty:
        return []  # TECHNICAL_DESIGN_PARTS reports it
    realized = _references(design.header.realized_use_cases)
    if NOT_APPLICABLE.match(inputs.lines[0]):
        if realized:
            return [Finding(CheckCode.INPUTS, INPUTS, f"is stated as not applicable, yet {REALIZED_USE_CASES} names use cases")]
        return []
    if not realized:
        return [Finding(CheckCode.INPUTS, REALIZED_USE_CASES, "is missing; a design whose Inputs apply names each use case it realizes")]
    findings: list[Finding] = []
    named_in_inputs = set(UUID_TEXT.findall(inputs.text))
    for position, reference in enumerate(realized):
        if reference["record_uuid"] not in named_in_inputs:
            findings.append(Finding(CheckCode.INPUTS, INPUTS, f"does not name the realized use case {reference['record_uuid']}"))
        if design.header.read_at_commit is None and not any(key in reference for key in READ_POINT_KEYS):
            findings.append(
                Finding(
                    CheckCode.INPUTS,
                    f"{REALIZED_USE_CASES}[{position}]",
                    "has no read point: give it read_at_commit or read_after_change_uuid, or give the design read_at_commit",
                )
            )
    return findings


def _references(value: Any) -> list[dict[str, Any]]:
    """The well-formed entries; the kernel's lint reports a malformed reference object."""
    if not isinstance(value, list):
        return []
    return [entry for entry in value if isinstance(entry, dict) and isinstance(entry.get("record_uuid"), str)]
