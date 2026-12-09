"""Reading a design and what sits beside it: the one class of effect the tool has, reading local files."""

from pathlib import Path

from technical_design_checks.domain.errors import TechnicalDesignUnreadableError
from technical_design_checks.domain.vocabulary import DESIGN_FILE_NAME, LOCK_FILE_NAME, REPOSITORY_MARKER


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise TechnicalDesignUnreadableError(f"{path} cannot be read: {error}") from error


def list_folder_files(design_path: Path) -> tuple[str, ...]:
    """Every file under the design's folder, as a path inside it, the record and hidden files and folders left out."""
    folder = design_path.parent
    found = []
    for candidate in folder.rglob("*"):
        inside = candidate.relative_to(folder)
        if candidate.is_file() and inside.as_posix() != DESIGN_FILE_NAME and not any(part.startswith(".") for part in inside.parts):
            found.append(inside.as_posix())
    return tuple(sorted(found))


def read_designs_beside(design_path: Path) -> tuple[str, ...]:
    """The text of the design in each other folder beside this design's folder; one that cannot be read is left out."""
    texts = []
    for candidate in sorted(design_path.parent.parent.glob(f"*/{DESIGN_FILE_NAME}")):
        if candidate.resolve() == design_path.resolve():
            continue
        try:
            texts.append(candidate.read_text(encoding="utf-8"))
        except OSError, UnicodeDecodeError:
            continue
    return tuple(texts)


def read_nearest_lock(design_path: Path) -> str | None:
    """The nearest selected-modules lock above the design's folder, within its repository; None when none is found."""
    for directory in design_path.resolve().parent.parents:
        lock = directory / LOCK_FILE_NAME
        if lock.is_file():
            try:
                return lock.read_text(encoding="utf-8")
            except OSError, UnicodeDecodeError:
                return None
        if (directory / REPOSITORY_MARKER).exists():
            return None
    return None
