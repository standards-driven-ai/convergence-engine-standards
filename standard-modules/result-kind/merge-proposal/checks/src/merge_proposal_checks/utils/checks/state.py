"""MERGE_PROPOSAL_STATE: a merge commit is given exactly when the status is merged. A status that is absent or not
one of the four is left to the other checks."""

from merge_proposal_checks.domain.check_codes import CheckCode
from merge_proposal_checks.domain.model import Finding, ResultDocument
from merge_proposal_checks.domain.shape import MERGED_STATUS, STATUSES
from merge_proposal_checks.utils.document import mapping_at

AT = "state.merge_commit"


def check_state(document: ResultDocument) -> list[Finding]:
    state = mapping_at(document, "state")
    if state is None or state.get("status") not in STATUSES:
        return []
    status = state["status"]
    has_merge_commit = "merge_commit" in state
    if status == MERGED_STATUS and not has_merge_commit:
        return [Finding(CheckCode.STATE, AT, "is missing though the status is merged")]
    if status != MERGED_STATUS and has_merge_commit:
        return [Finding(CheckCode.STATE, AT, f"is present though the status is {status}")]
    return []
