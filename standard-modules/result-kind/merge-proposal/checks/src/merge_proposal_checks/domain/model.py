"""What the checks read and report."""

from collections.abc import Mapping
from dataclasses import dataclass

from merge_proposal_checks.domain.check_codes import CheckCode

# A result as read from YAML, before any check: its shape is what the checks establish, so it is held as a mapping.
type ResultDocument = Mapping[object, object]


@dataclass(frozen=True)
class Finding:
    check: CheckCode
    at: str
    reason: str
