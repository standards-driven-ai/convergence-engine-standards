"""A technical design as parsed from its file, what the tool reads beside it, and what a check reports."""

from dataclasses import dataclass
from typing import Any

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.vocabulary import NONE_MARKER


@dataclass(frozen=True, slots=True)
class Finding:
    check: CheckCode
    at: str
    reason: str


@dataclass(frozen=True, slots=True)
class Field:
    """One `- **Label:** value` line of an entry; a line with no value is not a field."""

    label: str
    value: str


@dataclass(frozen=True, slots=True)
class Entry:
    """One `###` subsection of a part: a deferral or a question."""

    heading: str
    fields: tuple[Field, ...]

    @property
    def labels(self) -> tuple[str, ...]:
        return tuple(field.label for field in self.fields)

    def values_of(self, label: str) -> tuple[str, ...]:
        return tuple(field.value for field in self.fields if field.label == label)


@dataclass(frozen=True, slots=True)
class Part:
    """One `##` part: its written lines (blank ones dropped) and its `###` entries."""

    name: str
    lines: tuple[str, ...]
    entries: tuple[Entry, ...]

    @property
    def is_empty(self) -> bool:
        return not self.lines

    @property
    def holds_none(self) -> bool:
        return self.lines == (NONE_MARKER,)

    @property
    def text(self) -> str:
        return "\n".join(self.lines)


@dataclass(frozen=True, slots=True)
class Header:
    """The header fields the checks read, as written; the kernel's lint checks their types."""

    technical_design_uuid: str | None
    technical_design_slug: str | None
    product_slug: str | None
    is_confirmed: bool
    read_at_commit: Any
    realized_use_cases: Any
    made_under: Any
    owned_files: Any
    superseded_uuids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class TechnicalDesign:
    header: Header
    section_names: tuple[str, ...]
    parts: tuple[Part, ...]

    def part(self, name: str) -> Part | None:
        return next((part for part in self.parts if part.name == name), None)


@dataclass(frozen=True, slots=True)
class LockedModule:
    module_slug: str
    module_uuid: str
    commit: str


@dataclass(frozen=True, slots=True)
class Surroundings:
    """What the tool reads beside the design: the files in its folder, the lock where it sits, its earlier versions.

    `folder_files` are paths inside the design's folder, the record and hidden files left out. `locked_modules` is None
    where no lock was found. `earlier_versions` are the designs it supersedes, newest first; `unresolved_uuid` names a
    predecessor not found beside it.
    """

    folder_files: tuple[str, ...]
    locked_modules: tuple[LockedModule, ...] | None
    earlier_versions: tuple[TechnicalDesign, ...]
    unresolved_uuid: str | None
