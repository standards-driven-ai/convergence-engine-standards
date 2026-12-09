"""TECHNICAL_DESIGN_PARTS: every part present once, in order, never empty; a part that does not apply says why."""

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.model import Finding, Part, TechnicalDesign
from technical_design_checks.domain.vocabulary import NOT_APPLICABLE, PART_ORDER, PARTS_ALWAYS_APPLICABLE, PARTS_MAY_HOLD_NONE


def check_parts(design: TechnicalDesign) -> list[Finding]:
    findings: list[Finding] = []
    names = design.section_names
    for name in dict.fromkeys(names):
        if name not in PART_ORDER:
            findings.append(Finding(CheckCode.PARTS, name, "is a `##` section that is not a part"))
        elif names.count(name) > 1:
            findings.append(Finding(CheckCode.PARTS, name, "appears more than once"))
    findings.extend(Finding(CheckCode.PARTS, name, "is missing") for name in PART_ORDER if name not in names)
    furthest = -1
    for name in (name for name in dict.fromkeys(names) if name in PART_ORDER):
        position = PART_ORDER.index(name)
        if position < furthest:
            findings.append(Finding(CheckCode.PARTS, name, "is out of order; the parts run from 1. Inputs to 25. Stack"))
        furthest = max(furthest, position)
    for part in design.parts:
        findings.extend(_content_findings(part))
    return findings


def _content_findings(part: Part) -> list[Finding]:
    if part.is_empty:
        return [Finding(CheckCode.PARTS, part.name, "is empty; a part holds its content, or `Not applicable:` with the reason")]
    if part.holds_none and part.name not in PARTS_MAY_HOLD_NONE:
        return [Finding(CheckCode.PARTS, part.name, "may not hold `None.`; a part that does not apply says `Not applicable:` and why")]
    match = NOT_APPLICABLE.match(part.lines[0])
    if match is None:
        return []
    if part.name in PARTS_ALWAYS_APPLICABLE:
        return [Finding(CheckCode.PARTS, part.name, "always applies, so it is never stated as not applicable")]
    if not match.group("reason"):
        return [Finding(CheckCode.PARTS, part.name, "is stated as not applicable without a reason")]
    return []
