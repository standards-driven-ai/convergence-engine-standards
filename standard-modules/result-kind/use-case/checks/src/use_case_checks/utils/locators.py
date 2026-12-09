"""Pure: what a source's locator names, so its stored material can be found (definition.md § Sources)."""

import re
from dataclasses import dataclass
from enum import StrEnum, auto

UUID = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
SOURCE_ENTRY = re.compile(r"^(?P<type>[a-z-]+): (?P<locator>\S.*)$")
MEMBERS_STATEMENT = re.compile(r"^the member's statement of \d{4}-\d{2}-\d{2} (?P<where>\S.*)$")
_READERS = (
    ("record", re.compile(rf"^\{{record_kind: [a-z_]+, record_uuid: (?P<value>{UUID}),")),
    ("record", re.compile(rf"`(?P<value>{UUID})`")),
    ("url", re.compile(r"(?P<value>https?://[^\s`>)]+)")),
    ("path", re.compile(r"`(?P<value>[\w.-]*[/.][\w./-]*)`")),
)


class LocatorKind(StrEnum):
    RECORD = auto()  # a record UUID, bare or in a reference object
    URL = auto()
    PATH = auto()  # a path in the repository


@dataclass(frozen=True, slots=True)
class Locator:
    kind: LocatorKind
    value: str


def locate(source_text: str) -> Locator | None:
    """What a Sources bullet's locator names; a member's statement is read from where it was made. None: nothing readable."""
    entry = SOURCE_ENTRY.match(source_text)
    if entry is None:
        return None
    locator = entry.group("locator")
    statement = MEMBERS_STATEMENT.match(locator)
    if statement:
        locator = statement.group("where")
    for kind, pattern in _READERS:
        if match := pattern.search(locator):
            return Locator(LocatorKind(kind), match.group("value"))
    return None
