"""TECHNICAL_DESIGN_MADE_UNDER: the standard modules the design was made under, each pinned; a draft's agree with the lock."""

from typing import Any

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.model import Finding, LockedModule, TechnicalDesign
from technical_design_checks.domain.vocabulary import FULL_COMMIT, MADE_UNDER_KEYS, SLUG_VALUE, UUID_VALUE

MADE_UNDER = "made_under"


def check_made_under(design: TechnicalDesign, locked_modules: tuple[LockedModule, ...] | None) -> list[Finding]:
    entries = design.header.made_under
    if entries is None:
        return [Finding(CheckCode.MADE_UNDER, MADE_UNDER, "is missing; list each standard module the design applies, or `[]`")]
    if not isinstance(entries, list):
        return [Finding(CheckCode.MADE_UNDER, MADE_UNDER, "is not a list of standard modules")]
    findings: list[Finding] = []
    seen: set[str] = set()
    for position, entry in enumerate(entries):
        at = f"{MADE_UNDER}[{position}]"
        problem = _entry_problem(entry)
        if problem:
            findings.append(Finding(CheckCode.MADE_UNDER, at, problem))
            continue
        if entry["module_uuid"] in seen:
            findings.append(Finding(CheckCode.MADE_UNDER, at, f"repeats the module {entry['module_slug']}"))
            continue
        seen.add(entry["module_uuid"])
        if locked_modules is not None and not design.header.is_confirmed:
            findings.extend(Finding(CheckCode.MADE_UNDER, at, reason) for reason in _lock_disagreement(entry, locked_modules))
    return findings


def _entry_problem(entry: Any) -> str | None:
    if not isinstance(entry, dict) or set(entry) != set(MADE_UNDER_KEYS):
        return f"holds exactly {', '.join(MADE_UNDER_KEYS)}"
    if not isinstance(entry["module_slug"], str) or not SLUG_VALUE.match(entry["module_slug"]):
        return "module_slug is not words joined by hyphens"
    if not isinstance(entry["module_uuid"], str) or not UUID_VALUE.match(entry["module_uuid"]):
        return "module_uuid is not a lowercase UUID"
    if not isinstance(entry["commit"], str) or not FULL_COMMIT.match(entry["commit"]):
        return "commit is not a full, lowercase commit hash"
    return None


def _lock_disagreement(entry: dict[str, str], locked_modules: tuple[LockedModule, ...]) -> list[str]:
    locked = next((module for module in locked_modules if module.module_uuid == entry["module_uuid"]), None)
    if locked is None:
        return [f"names {entry['module_slug']}, which the lock where the design sits does not pin"]
    if locked.module_slug != entry["module_slug"]:
        return [f"names the module {locked.module_uuid} as {entry['module_slug']}; the lock calls it {locked.module_slug}"]
    if locked.commit != entry["commit"]:
        return [f"pins {entry['module_slug']} at {entry['commit']}; the lock where the design sits pins {locked.commit}"]
    return []
