"""MERGE_PROPOSAL_VALUES: each value outside `implements` holds its form. A field that is absent, or whose parent is not
a mapping, is left to MERGE_PROPOSAL_FIELDS."""

from collections.abc import Callable, Mapping

from merge_proposal_checks.domain.check_codes import CheckCode
from merge_proposal_checks.domain.model import Finding, ResultDocument
from merge_proposal_checks.domain.shape import CHECKS_FIELD, OUTCOMES, STATUSES
from merge_proposal_checks.utils.document import mapping_at
from merge_proposal_checks.utils.formats import is_full_commit, is_text, is_web_address
from merge_proposal_checks.utils.standard_citation import citation_problems

NOT_TEXT = "is not text"
NOT_FULL_COMMIT = "is not a full commit hash"

# Each sub-field's form: (field, sub-field, the test its value passes, the reason when it fails).
SUB_FIELD_FORMS: tuple[tuple[str, str, Callable[[object], bool], str], ...] = (
    ("repository", "clone", is_text, NOT_TEXT),
    ("repository", "workspace_reference", is_text, NOT_TEXT),
    ("proposal", "id", is_text, NOT_TEXT),
    ("proposal", "address", is_web_address, "is not an https:// or http:// address"),
    ("head", "branch", is_text, NOT_TEXT),
    ("head", "commit", is_full_commit, NOT_FULL_COMMIT),
    ("base", "branch", is_text, NOT_TEXT),
    ("base", "commit", is_full_commit, NOT_FULL_COMMIT),
    ("checked_against", "kernel", is_full_commit, NOT_FULL_COMMIT),
    ("state", "status", lambda value: value in STATUSES, f"is not one of {', '.join(STATUSES)}"),
    ("state", "merge_commit", is_full_commit, NOT_FULL_COMMIT),
)


def check_values(document: ResultDocument) -> list[Finding]:
    findings = []
    for field, sub_field, holds_its_form, reason in SUB_FIELD_FORMS:
        container = mapping_at(document, field)
        if container is not None and sub_field in container and not holds_its_form(container[sub_field]):
            findings.append(_finding(f"{field}.{sub_field}", reason))
    return findings + _standards_findings(document) + _check_entry_findings(document)


def _standards_findings(document: ResultDocument) -> list[Finding]:
    checked_against = mapping_at(document, "checked_against")
    standards = checked_against.get("standards") if checked_against is not None else None
    if not isinstance(standards, list):
        return []
    findings = []
    for position, citation in enumerate(standards):
        at = f"checked_against.standards[{position}]"
        findings += [
            _finding(at if sub_field is None else f"{at}.{sub_field}", reason) for sub_field, reason in citation_problems(citation)
        ]
    return findings


def _check_entry_findings(document: ResultDocument) -> list[Finding]:
    entries = document.get(CHECKS_FIELD)
    if not isinstance(entries, list):
        return []
    findings = []
    seen: set[str] = set()
    for index, entry in enumerate(entries):
        if not isinstance(entry, Mapping):
            continue
        at = f"{CHECKS_FIELD}[{index}]"
        if "check" in entry:
            name = entry["check"]
            if not is_text(name):
                findings.append(_finding(f"{at}.check", NOT_TEXT))
            elif name in seen:
                findings.append(_finding(f"{at}.check", f"repeats the check {name}"))
            else:
                seen.add(name)
        if "outcome" in entry and entry["outcome"] not in OUTCOMES:
            findings.append(_finding(f"{at}.outcome", f"is not one of {', '.join(OUTCOMES)}"))
    return findings


def _finding(at: str, reason: str) -> Finding:
    return Finding(CheckCode.VALUES, at, reason)
