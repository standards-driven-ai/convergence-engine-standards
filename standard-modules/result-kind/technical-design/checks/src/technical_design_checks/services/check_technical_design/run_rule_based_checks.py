"""Composed: every rule-based check, in the definition's order, on one parsed design and what sits beside it."""

from technical_design_checks.domain.model import Finding, Surroundings, TechnicalDesign
from technical_design_checks.utils.checks.entries import check_deferrals, check_open_questions
from technical_design_checks.utils.checks.inputs import check_inputs
from technical_design_checks.utils.checks.made_under import check_made_under
from technical_design_checks.utils.checks.owned_files import check_owned_files
from technical_design_checks.utils.checks.parts import check_parts
from technical_design_checks.utils.checks.versions import check_versions


def run_rule_based_checks(design: TechnicalDesign, surroundings: Surroundings) -> list[Finding]:
    return [
        *check_parts(design),
        *check_inputs(design),
        *check_made_under(design, surroundings.locked_modules),
        *check_owned_files(design, surroundings.folder_files),
        *check_deferrals(design),
        *check_open_questions(design),
        *check_versions(design, surroundings.earlier_versions, surroundings.unresolved_uuid),
    ]
