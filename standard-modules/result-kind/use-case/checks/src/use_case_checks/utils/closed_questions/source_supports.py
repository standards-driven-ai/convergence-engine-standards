"""USE_CASE_SOURCE_SUPPORTS's planner: each statement, with the stored text of the sources it cites.

A listed source whose stored material cannot be read is a finding, never a pass, and the statements citing it are not
asked about. A statement with no tags, or citing an unlisted source, is USE_CASE_SOURCES's to report.
"""

from collections.abc import Mapping

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.closed_questions import QuestionItem, SourceMaterial
from use_case_checks.domain.model import Finding, UseCase
from use_case_checks.utils.statements import statements

UNREADABLE = "cannot be read, so no statement citing it can be checked"


def plan_source_supports(
    use_case: UseCase, listed: Mapping[str, str], materials: Mapping[str, SourceMaterial]
) -> tuple[tuple[QuestionItem, ...], tuple[Finding, ...]]:
    """`listed` maps each source's identifier to its bullet's text; `materials` maps it to its stored material."""
    findings = tuple(
        Finding(CheckCode.SOURCE_SUPPORTS, identifier, f"{UNREADABLE}: {material.why_unreadable}")
        for identifier, material in materials.items()
        if material.text is None
    )
    items = []
    for statement in statements(use_case):
        tags = statement.source_tags or ()
        if not tags or any(tag not in listed or materials[tag].text is None for tag in tags):
            continue
        cited = "\n\n".join(f"Source {tag} ({listed[tag]}):\n{materials[tag].text}" for tag in tags)
        state = f"Statement ({statement.at}): {statement.text}\n\n{cited}"
        items.append(QuestionItem(CheckCode.SOURCE_SUPPORTS, statement.at, statement.text, state))
    return tuple(items), findings
