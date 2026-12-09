"""Pure check of a standard module's citation: exactly its UUID, slug and version (definition.md § Shape)."""

from collections.abc import Callable, Mapping

from merge_proposal_checks.domain.shape import STANDARD_CITATION_FIELDS
from merge_proposal_checks.utils.formats import is_slug, is_uuid, is_version

SUB_FIELD_FORMS: tuple[tuple[str, Callable[[object], bool], str], ...] = (
    ("module_uuid", is_uuid, "is not a UUID"),
    ("module_slug", is_slug, "is not a standard module's slug, words joined by hyphens"),
    ("version", is_version, "is not a version, MAJOR.MINOR.PATCH"),
)


def citation_problems(citation: object) -> list[tuple[str | None, str]]:
    """Each problem as (the sub-field, or None for the citation as a whole; the reason)."""
    if not isinstance(citation, Mapping):
        return [(None, "is not a mapping of module_uuid, module_slug and version")]
    problems: list[tuple[str | None, str]] = [(field, "is missing") for field in STANDARD_CITATION_FIELDS if field not in citation]
    problems += [(str(key), "is not a sub-field of a standard citation") for key in citation if key not in STANDARD_CITATION_FIELDS]
    problems += [(field, reason) for field, holds, reason in SUB_FIELD_FORMS if field in citation and not holds(citation[field])]
    return problems
