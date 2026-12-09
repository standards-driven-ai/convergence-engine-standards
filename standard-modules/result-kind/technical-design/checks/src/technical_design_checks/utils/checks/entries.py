"""TECHNICAL_DESIGN_DEFERRALS and TECHNICAL_DESIGN_OPEN_QUESTIONS: each entry of a listing part has its form and fields."""

import re

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.model import Entry, Finding, TechnicalDesign
from technical_design_checks.domain.vocabulary import (
    AFFECTS,
    AFFECTS_NOTHING,
    DEFERRAL_FIELDS,
    DEFERRAL_HEADING,
    DEFERRED_SCOPE,
    OPEN_QUESTIONS,
    QUESTION_FIELDS,
    QUESTION_HEADING,
)


def check_deferrals(design: TechnicalDesign) -> list[Finding]:
    return _check_entries(design, DEFERRED_SCOPE, DEFERRAL_HEADING, "DS-{n}: {what is deferred}", DEFERRAL_FIELDS, CheckCode.DEFERRALS)


def check_open_questions(design: TechnicalDesign) -> list[Finding]:
    findings = _check_entries(design, OPEN_QUESTIONS, QUESTION_HEADING, "Q-{n}: {the question}", QUESTION_FIELDS, CheckCode.OPEN_QUESTIONS)
    part = design.part(OPEN_QUESTIONS)
    for entry in part.entries if part else ():
        match = QUESTION_HEADING.match(entry.heading)
        affected = [item.strip() for value in entry.values_of(AFFECTS) for item in value.split(",") if item.strip()]
        if match and AFFECTS_NOTHING in affected:
            findings.append(
                Finding(CheckCode.OPEN_QUESTIONS, f"Q-{match.group('number')}", "Affects holds `None`; a question here changes the design")
            )
    return findings


def _check_entries(
    design: TechnicalDesign, part_name: str, heading: re.Pattern[str], form: str, labels: tuple[str, ...], check: CheckCode
) -> list[Finding]:
    part = design.part(part_name)
    if part is None or part.is_empty or part.holds_none:
        return []
    if not part.entries:
        return [Finding(check, part_name, f"holds no `### {form}` entry; with none, the part holds `None.`")]
    findings: list[Finding] = []
    seen: set[str] = set()
    for entry in part.entries:
        match = heading.match(entry.heading)
        if match is None:
            findings.append(Finding(check, f"### {entry.heading}", f"is not of the form `### {form}`"))
            continue
        identifier = entry.heading.split(":", 1)[0]
        if identifier in seen:
            findings.append(Finding(check, identifier, "repeats an identifier"))
        seen.add(identifier)
        findings.extend(_field_findings(check, identifier, entry, labels))
    return findings


def _field_findings(check: CheckCode, identifier: str, entry: Entry, labels: tuple[str, ...]) -> list[Finding]:
    missing = [label for label in labels if label not in entry.labels]
    repeated = [label for label in labels if entry.labels.count(label) > 1]
    findings = []
    if missing:
        findings.append(Finding(check, identifier, f"lacks {', '.join(missing)}"))
    if repeated:
        findings.append(Finding(check, identifier, f"holds {', '.join(repeated)} more than once"))
    present = [label for label in entry.labels if label in labels]
    if not missing and not repeated and present != list(labels):
        findings.append(Finding(check, identifier, f"holds its lines out of order; they run {', '.join(labels)}"))
    return findings
