"""Use case: check one technical design, with the files in its folder, under the definition's rule-based checks."""

from pathlib import Path

from technical_design_checks.domain.model import Finding, Surroundings
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design
from technical_design_checks.services.check_technical_design.run_rule_based_checks import run_rule_based_checks
from technical_design_checks.utils.files import list_folder_files, read_nearest_lock, read_text
from technical_design_checks.utils.lock import read_locked_modules


def check_technical_design_file(path: Path) -> list[Finding]:
    """The findings for the design at `path`; raises TechnicalDesignUnreadableError when it cannot be read as one.

    Its owned files are the files in its folder; the lock is the nearest above that folder.
    """
    design = parse_technical_design(read_text(path))
    lock_text = read_nearest_lock(path)
    surroundings = Surroundings(
        folder_files=list_folder_files(path),
        locked_modules=read_locked_modules(lock_text) if lock_text is not None else None,
    )
    return run_rule_based_checks(design, surroundings)
