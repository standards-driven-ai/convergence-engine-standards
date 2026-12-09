"""Use case: check one merge-proposal result file under the definition's rule-based checks."""

from pathlib import Path

from merge_proposal_checks.domain.model import Finding
from merge_proposal_checks.services.check_merge_proposal.run_rule_based_checks import run_rule_based_checks
from merge_proposal_checks.utils.document import parse_result
from merge_proposal_checks.utils.files import read_text


def check_merge_proposal_file(path: Path) -> list[Finding]:
    """The findings for the result at `path`; raises MergeProposalUnreadableError when it cannot be read as one."""
    return run_rule_based_checks(parse_result(read_text(path)))
