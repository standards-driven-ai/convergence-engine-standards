"""Reading result files: the one effect the tool has."""

from pathlib import Path

from merge_proposal_checks.domain.errors import MergeProposalUnreadableError


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise MergeProposalUnreadableError(f"{path} cannot be read: {error}") from error
