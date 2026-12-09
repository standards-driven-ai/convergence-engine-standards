"""USE_CASE_VERSIONS: a use case that supersedes another resolves it, and reuses no criterion number for a different criterion."""

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.model import Finding, SupersessionChain, UseCase
from use_case_checks.domain.vocabulary import CRITERION_PARTS

SUPERSEDES = "supersedes"


def check_versions(use_case: UseCase, chain: SupersessionChain) -> list[Finding]:
    if not use_case.header.superseded_uuids:
        return []
    if chain.unresolved_uuid is not None:
        return [Finding(CheckCode.VERSIONS, SUPERSEDES, f"names {chain.unresolved_uuid}, and no use case beside this file has that UUID")]
    findings: list[Finding] = []
    earlier_names: dict[str, set[str]] = {}
    for superseded in chain.superseded_use_cases:
        for criterion in superseded.entries(*CRITERION_PARTS):
            if criterion.identifier:
                earlier_names.setdefault(criterion.identifier, set()).add(criterion.short_name)
    findings.extend(
        Finding(
            CheckCode.VERSIONS,
            criterion.name,
            f"was `{', '.join(sorted(earlier_names[criterion.identifier]))}` in a use case it supersedes; "
            "a new or changed criterion takes a number never used",
        )
        for criterion in use_case.entries(*CRITERION_PARTS)
        if criterion.identifier in earlier_names and earlier_names[criterion.identifier] != {criterion.short_name}
    )
    return findings
