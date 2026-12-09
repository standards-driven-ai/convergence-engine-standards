"""USE_CASE_SOURCES: every statement tagged with listed sources; every source typed, located and cited."""

import re

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.model import Finding, UseCase
from use_case_checks.domain.vocabulary import SOURCE_TAG, SOURCE_TYPES, SOURCES
from use_case_checks.utils.locators import SOURCE_ENTRY
from use_case_checks.utils.locators import UUID as _UUID
from use_case_checks.utils.statements import statements

# definition.md § Sources: a record UUID, a reference object, a URL, a repository path, or the member's statement.
PERMITTED_LOCATORS = (
    re.compile(rf"`{_UUID}`"),
    re.compile(rf"^\{{record_kind: [a-z_]+, record_uuid: {_UUID}, record_title: \".+\"(?:, (?:part|section): .+)?\}}$"),
    re.compile(r"https?://\S+"),
    re.compile(r"`[\w.-]*[/.][\w./-]*`"),
    re.compile(r"^the member's statement of \d{4}-\d{2}-\d{2} \S.*$"),
)


def check_sources(use_case: UseCase) -> list[Finding]:
    listed = listed_sources(use_case)
    findings: list[Finding] = []
    cited: set[str] = set()
    for statement in statements(use_case):
        at, tags = statement.at, statement.source_tags
        if tags is None:
            findings.append(Finding(CheckCode.SOURCES, at, "names no source"))
            continue
        for tag in tags:
            cited.add(tag)
            if not SOURCE_TAG.match(tag):
                findings.append(Finding(CheckCode.SOURCES, at, f"cites `{tag}`, which is not a source tag"))
            elif tag not in listed:
                findings.append(Finding(CheckCode.SOURCES, at, f"cites {tag}, which is not listed under Sources"))
    for identifier, text in listed.items():
        findings.extend(Finding(CheckCode.SOURCES, identifier, problem) for problem in _source_problems(text))
        if identifier not in cited:
            findings.append(Finding(CheckCode.SOURCES, identifier, "is never cited"))
    return findings


def listed_sources(use_case: UseCase) -> dict[str, str]:
    sources = use_case.part(SOURCES)
    return {bullet.identifier: bullet.text for bullet in sources.bullets if bullet.identifier} if sources else {}


def _source_problems(text: str) -> list[str]:
    entry = SOURCE_ENTRY.match(text)
    if entry is None:
        return ["is not of the form `{type}: {locator}`"]
    problems = []
    if entry.group("type") not in SOURCE_TYPES:
        problems.append(f"has type `{entry.group('type')}`, not one of {', '.join(SOURCE_TYPES)}")
    if not any(locator.search(entry.group("locator")) for locator in PERMITTED_LOCATORS):
        problems.append("has no locator of a permitted form")
    return problems
