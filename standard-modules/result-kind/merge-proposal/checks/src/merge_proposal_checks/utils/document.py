"""Reading a result's text as one YAML mapping."""

from collections.abc import Mapping

import yaml

from merge_proposal_checks.domain.errors import MergeProposalUnreadableError
from merge_proposal_checks.domain.model import ResultDocument


def parse_result(text: str) -> ResultDocument:
    """The result as a mapping; raises MergeProposalUnreadableError when the text is not YAML or not one mapping."""
    try:
        document: object = yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise MergeProposalUnreadableError(f"not YAML: {error}") from error
    if not isinstance(document, Mapping):
        raise MergeProposalUnreadableError("not one YAML mapping")
    return document


def mapping_at(container: Mapping[object, object], field: str) -> Mapping[object, object] | None:
    """The field's value when it is a mapping; None when it is absent or of another form, which other checks report."""
    value = container.get(field)
    return value if isinstance(value, Mapping) else None
