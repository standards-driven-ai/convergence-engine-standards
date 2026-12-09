"""Use case: check one technical design, with the files in its folder, under the definition's rule-based checks."""

from pathlib import Path

from technical_design_checks.domain.errors import TechnicalDesignUnreadableError
from technical_design_checks.domain.model import Finding, Surroundings, TechnicalDesign
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design
from technical_design_checks.services.check_technical_design.run_rule_based_checks import run_rule_based_checks
from technical_design_checks.utils.files import list_folder_files, read_designs_beside, read_nearest_lock, read_text
from technical_design_checks.utils.lock import read_locked_modules
from technical_design_checks.utils.supersession import resolve_supersession_chain


def check_technical_design_file(path: Path) -> list[Finding]:
    """The findings for the design at `path`; raises TechnicalDesignUnreadableError when it cannot be read as one.

    Its owned files are the files in its folder; the lock is the nearest above that folder; its earlier versions are the
    designs in the folders beside it. A file there that is not a readable design is not one of them, and a predecessor
    not found is reported by TECHNICAL_DESIGN_VERSIONS.
    """
    design = parse_technical_design(read_text(path))
    lock_text = read_nearest_lock(path)
    earlier: tuple[TechnicalDesign, ...] = ()
    unresolved: str | None = None
    if design.header.superseded_uuids:
        earlier, unresolved = resolve_supersession_chain(design, _readable_designs(read_designs_beside(path)))
    surroundings = Surroundings(
        folder_files=list_folder_files(path),
        locked_modules=read_locked_modules(lock_text) if lock_text is not None else None,
        earlier_versions=earlier,
        unresolved_uuid=unresolved,
    )
    return run_rule_based_checks(design, surroundings)


def _readable_designs(texts: tuple[str, ...]) -> tuple[TechnicalDesign, ...]:
    designs = []
    for text in texts:
        try:
            designs.append(parse_technical_design(text))
        except TechnicalDesignUnreadableError:
            continue
    return tuple(designs)
