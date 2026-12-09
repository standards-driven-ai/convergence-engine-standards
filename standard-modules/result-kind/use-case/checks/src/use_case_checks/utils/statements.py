"""Pure: every statement that must name its sources (definition.md § Sources), where it is and what it says."""

from use_case_checks.domain.model import Entry, Statement, UseCase
from use_case_checks.domain.vocabulary import (
    ACCEPTANCE_CRITERIA,
    ACTOR,
    ASSUMPTIONS,
    CONSTRAINTS,
    GOAL,
    OUT_OF_SCOPE,
    PRECONDITIONS,
    QUALITY_CRITERIA,
    SOURCES_FIELD,
    TRIGGERS,
)

TAGGED_STATEMENT_PARTS = (ASSUMPTIONS, PRECONDITIONS, TRIGGERS)
SOURCED_ENTRY_PARTS = (ACCEPTANCE_CRITERIA, QUALITY_CRITERIA, CONSTRAINTS, OUT_OF_SCOPE)


def statements(use_case: UseCase) -> tuple[Statement, ...]:
    """Each statement, by its identifier or its part's name, with its source tags; None where it names none.

    A criterion, constraint or deferral names its sources on its Sources line, and says what its other lines say.
    """
    found = [
        Statement(part.name, part.text, part.closing_tags)
        for name in (GOAL, ACTOR)
        if (part := use_case.part(name)) and not part.holds_none
    ]
    found.extend(
        Statement(bullet.identifier or part.name, bullet.text, bullet.source_tags)
        for name in TAGGED_STATEMENT_PARTS
        if (part := use_case.part(name))
        for bullet in part.bullets
    )
    found.extend(Statement(f"step {step.number}", step.text, step.source_tags) for step in use_case.main_steps)
    found.extend(
        Statement(f"{flow.name} step {step.number}", step.text, step.source_tags) for flow in use_case.flows for step in flow.steps
    )
    found.extend(
        Statement(entry.name, entry_text(entry), tuple(tag.strip() for tag in value.split(",")))
        for entry in use_case.entries(*SOURCED_ENTRY_PARTS)
        for value in entry.values_of(SOURCES_FIELD)
    )
    return tuple(found)


def entry_text(entry: Entry, *labels: str) -> str:
    """An entry's fields as written, one per line: only those labelled `labels` when given, else all but Sources."""
    return "\n".join(
        f"- **{field.label}** {field.value}"
        for field in entry.fields
        if (field.label in labels if labels else field.label != SOURCES_FIELD)
    )
