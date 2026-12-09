"""Following a design's supersession chain through the versions at hand."""

from technical_design_checks.domain.model import TechnicalDesign


def resolve_supersession_chain(
    design: TechnicalDesign, candidates: tuple[TechnicalDesign, ...]
) -> tuple[tuple[TechnicalDesign, ...], str | None]:
    """The versions `design` supersedes, newest first, following the first UUID each supersedes; and a UUID not found."""
    by_uuid = {candidate.header.technical_design_uuid: candidate for candidate in candidates if candidate.header.technical_design_uuid}
    earlier: list[TechnicalDesign] = []
    seen = {design.header.technical_design_uuid}
    current = design
    while current.header.superseded_uuids:
        predecessor_uuid = current.header.superseded_uuids[0]
        predecessor = by_uuid.get(predecessor_uuid)
        if predecessor is None or predecessor_uuid in seen:
            return tuple(earlier), predecessor_uuid
        earlier.append(predecessor)
        seen.add(predecessor_uuid)
        current = predecessor
    return tuple(earlier), None
