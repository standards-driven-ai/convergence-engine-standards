"""Composed: every rule-based check the definition states, run on one result."""

from merge_proposal_checks.domain.model import Finding, ResultDocument
from merge_proposal_checks.utils.checks.fields import check_fields
from merge_proposal_checks.utils.checks.implements import check_implements
from merge_proposal_checks.utils.checks.state import check_state
from merge_proposal_checks.utils.checks.values import check_values

RULE_BASED_CHECKS = (check_fields, check_implements, check_values, check_state)


def run_rule_based_checks(document: ResultDocument) -> list[Finding]:
    return [finding for check in RULE_BASED_CHECKS for finding in check(document)]
