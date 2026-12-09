"""Following a use case's supersession chain through the use cases at hand."""

from use_case_checks.domain.model import SupersessionChain, UseCase


def resolve_supersession_chain(use_case: UseCase, candidates: tuple[UseCase, ...]) -> SupersessionChain:
    """The use cases `use_case` supersedes, newest first, following the first UUID each supersedes."""
    by_uuid = {candidate.header.use_case_uuid: candidate for candidate in candidates if candidate.header.use_case_uuid}
    earlier: list[UseCase] = []
    seen = {use_case.header.use_case_uuid}
    current = use_case
    while current.header.superseded_uuids:
        predecessor_uuid = current.header.superseded_uuids[0]
        predecessor = by_uuid.get(predecessor_uuid)
        if predecessor is None or predecessor_uuid in seen:
            return SupersessionChain(tuple(earlier), predecessor_uuid)
        earlier.append(predecessor)
        seen.add(predecessor_uuid)
        current = predecessor
    return SupersessionChain(tuple(earlier), None)
