"""MERGE_PROPOSAL_IMPLEMENTS: `implements` takes exactly one of its two forms, each sub-field in its form."""

from collections.abc import Mapping

from merge_proposal_checks.domain.check_codes import CheckCode
from merge_proposal_checks.domain.model import Finding, ResultDocument
from merge_proposal_checks.domain.shape import DESIGN_WORK_FIELDS, IMPLEMENTS_FIELD, UPKEEP_FIELDS, UPKEEP_STANDARD_FIELDS
from merge_proposal_checks.utils.formats import is_one_line_text, is_reference, is_text, is_uuid, is_version, is_version_or_full_commit

MISSING = "is missing"


def check_implements(document: ResultDocument) -> list[Finding]:
    if IMPLEMENTS_FIELD not in document:
        return []
    implements = document[IMPLEMENTS_FIELD]
    if not isinstance(implements, Mapping):
        return [_finding(IMPLEMENTS_FIELD, "is not a mapping in one of its two forms")]
    strays = [_finding(f"{IMPLEMENTS_FIELD}.{key}", "is a sub-field of neither form") for key in implements if not _in_a_form(key)]
    design_work = any(key in DESIGN_WORK_FIELDS for key in implements)
    upkeep = any(key in UPKEEP_FIELDS for key in implements)
    if design_work and upkeep:
        return [*strays, _finding(IMPLEMENTS_FIELD, "mixes the design-work form and the upkeep form")]
    if design_work:
        return strays + _design_work_findings(implements)
    if upkeep:
        return strays + _upkeep_findings(implements)
    return [*strays, _finding(IMPLEMENTS_FIELD, "holds neither the design-work form nor the upkeep form")]


def _in_a_form(key: object) -> bool:
    return key in DESIGN_WORK_FIELDS or key in UPKEEP_FIELDS


def _design_work_findings(implements: Mapping[object, object]) -> list[Finding]:
    findings = _missing_findings(implements, DESIGN_WORK_FIELDS, IMPLEMENTS_FIELD)
    if "design_uuid" in implements and not is_uuid(implements["design_uuid"]):
        findings.append(_finding(f"{IMPLEMENTS_FIELD}.design_uuid", "is not a UUID"))
    if "design_version" in implements and not is_version(implements["design_version"]):
        findings.append(_finding(f"{IMPLEMENTS_FIELD}.design_version", "is not a version, MAJOR.MINOR.PATCH"))
    if "fulfils" in implements:
        fulfils = implements["fulfils"]
        if not isinstance(fulfils, list) or not fulfils or not all(is_text(item) for item in fulfils):
            findings.append(_finding(f"{IMPLEMENTS_FIELD}.fulfils", "is not a list of at least one id"))
    return findings


def _upkeep_findings(implements: Mapping[object, object]) -> list[Finding]:
    findings = _missing_findings(implements, UPKEEP_FIELDS, IMPLEMENTS_FIELD)
    if "standard" in implements:
        findings += _standard_findings(implements["standard"])
    if "scope" in implements and not is_one_line_text(implements["scope"]):
        findings.append(_finding(f"{IMPLEMENTS_FIELD}.scope", "is not one line of text"))
    return findings


def _standard_findings(standard: object) -> list[Finding]:
    at = f"{IMPLEMENTS_FIELD}.standard"
    if not isinstance(standard, Mapping):
        return [_finding(at, "is not a mapping of reference and version")]
    findings = _missing_findings(standard, UPKEEP_STANDARD_FIELDS, at)
    findings += [_finding(f"{at}.{key}", "is not a sub-field of standard") for key in standard if key not in UPKEEP_STANDARD_FIELDS]
    if "reference" in standard and not is_reference(standard["reference"]):
        findings.append(_finding(f"{at}.reference", "is not a reference, kind:slug"))
    if "version" in standard and not is_version_or_full_commit(standard["version"]):
        findings.append(_finding(f"{at}.version", "is neither a version nor a full commit hash"))
    return findings


def _missing_findings(container: Mapping[object, object], fields: tuple[str, ...], at: str) -> list[Finding]:
    return [_finding(f"{at}.{field}", MISSING) for field in fields if field not in container]


def _finding(at: str, reason: str) -> Finding:
    return Finding(CheckCode.IMPLEMENTS, at, reason)
