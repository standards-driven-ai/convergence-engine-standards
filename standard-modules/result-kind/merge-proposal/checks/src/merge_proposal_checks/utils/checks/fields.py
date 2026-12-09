"""MERGE_PROPOSAL_FIELDS: every field and sub-field always present is there, no other appears, and each holds its form."""

from collections.abc import Mapping, Sequence

from merge_proposal_checks.domain.check_codes import CheckCode
from merge_proposal_checks.domain.model import Finding, ResultDocument
from merge_proposal_checks.domain.shape import (
    CHECK_ENTRY_FIELDS,
    CHECKS_FIELD,
    OPTIONAL_SUB_FIELDS,
    REQUIRED_SUB_FIELDS,
    TOP_LEVEL_FIELDS,
)
from merge_proposal_checks.utils.document import mapping_at

MISSING = "is missing"


def check_fields(document: ResultDocument) -> list[Finding]:
    findings = [_finding(field, MISSING) for field in TOP_LEVEL_FIELDS if field not in document]
    findings += [_finding(str(key), "is not a field of a merge-proposal result") for key in document if key not in TOP_LEVEL_FIELDS]
    for field, required in REQUIRED_SUB_FIELDS.items():
        if field in document:
            findings += _sub_field_findings(field, document[field], required, OPTIONAL_SUB_FIELDS.get(field, ()))
    findings += _standards_findings(document)
    if CHECKS_FIELD in document:
        findings += _check_entry_findings(document[CHECKS_FIELD])
    return findings


def _sub_field_findings(at: str, value: object, required: Sequence[str], optional: Sequence[str]) -> list[Finding]:
    if not isinstance(value, Mapping):
        return [_finding(at, "is not a mapping of its sub-fields")]
    findings = [_finding(f"{at}.{sub_field}", MISSING) for sub_field in required if sub_field not in value]
    findings += [_finding(f"{at}.{key}", f"is not a sub-field of {at}") for key in value if key not in (*required, *optional)]
    return findings


def _standards_findings(document: ResultDocument) -> list[Finding]:
    checked_against = mapping_at(document, "checked_against")
    if checked_against is None or "standards" not in checked_against or isinstance(checked_against["standards"], list):
        return []
    return [_finding("checked_against.standards", "is not a list of standard modules, each by UUID, slug and version")]


def _check_entry_findings(entries: object) -> list[Finding]:
    if not isinstance(entries, list) or not entries:
        return [_finding(CHECKS_FIELD, "is not a list of at least one check")]
    findings = []
    for index, entry in enumerate(entries):
        findings += _sub_field_findings(f"{CHECKS_FIELD}[{index}]", entry, CHECK_ENTRY_FIELDS, ())
    return findings


def _finding(at: str, reason: str) -> Finding:
    return Finding(CheckCode.FIELDS, at, reason)
