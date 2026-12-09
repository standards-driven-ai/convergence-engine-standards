"""The checks the merge-proposal definition states (definition.md § Checks)."""

from enum import StrEnum


class CheckCode(StrEnum):
    FIELDS = "MERGE_PROPOSAL_FIELDS"
    IMPLEMENTS = "MERGE_PROPOSAL_IMPLEMENTS"
    VALUES = "MERGE_PROPOSAL_VALUES"
    STATE = "MERGE_PROPOSAL_STATE"
