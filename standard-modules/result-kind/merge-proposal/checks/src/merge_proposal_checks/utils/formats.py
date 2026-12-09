"""The forms a result's values take (definition.md § Shape): each a pure test of one value."""

import re
from typing import TypeGuard
from uuid import UUID

FULL_COMMIT = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
REFERENCE = re.compile(r"[a-z]+(?:_[a-z]+)*:[a-z0-9]+(?:-[a-z0-9]+)*")
WEB_ADDRESS_SCHEMES = ("https://", "http://")


def is_text(value: object) -> TypeGuard[str]:
    return isinstance(value, str) and value.strip() != ""


def is_one_line_text(value: object) -> bool:
    return is_text(value) and "\n" not in value


def is_full_commit(value: object) -> bool:
    return isinstance(value, str) and FULL_COMMIT.fullmatch(value) is not None


def is_version(value: object) -> bool:
    return isinstance(value, str) and VERSION.fullmatch(value) is not None


def is_version_or_full_commit(value: object) -> bool:
    return is_version(value) or is_full_commit(value)


def is_slug(value: object) -> bool:
    return isinstance(value, str) and SLUG.fullmatch(value) is not None


def is_reference(value: object) -> bool:
    """A record cited as `kind:slug`."""
    return isinstance(value, str) and REFERENCE.fullmatch(value) is not None


def is_uuid(value: object) -> bool:
    """A UUID in its canonical form: lowercase, hyphenated."""
    if not isinstance(value, str):
        return False
    try:
        return str(UUID(value)) == value
    except ValueError:
        return False


def is_web_address(value: object) -> bool:
    return isinstance(value, str) and any(value.startswith(scheme) and len(value) > len(scheme) for scheme in WEB_ADDRESS_SCHEMES)
