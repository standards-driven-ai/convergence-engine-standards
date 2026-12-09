"""Pure readers of a design's Markdown: each reads one shape of text and returns it as domain values."""

from typing import Any

import yaml

from technical_design_checks.domain.errors import TechnicalDesignUnreadableError
from technical_design_checks.domain.model import Field, Header
from technical_design_checks.domain.vocabulary import FIELD_LINE

FRONT_MATTER_FENCE = "---"
CODE_FENCE = "```"

Section = tuple[str, tuple[str, ...]]


def split_front_matter(text: str) -> tuple[str, str]:
    """The header's YAML and the body after it."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != FRONT_MATTER_FENCE:
        raise TechnicalDesignUnreadableError("the file does not start with a `---` header")
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == FRONT_MATTER_FENCE:
            return "\n".join(lines[1:index]), "\n".join(lines[index + 1 :])
    raise TechnicalDesignUnreadableError("the header has no closing `---`")


def read_header(front_matter: str) -> Header:
    try:
        fields = yaml.safe_load(front_matter)
    except yaml.YAMLError as error:
        raise TechnicalDesignUnreadableError(f"the header is not YAML: {error}") from error
    if not isinstance(fields, dict):
        raise TechnicalDesignUnreadableError("the header is not a mapping of fields")
    supersedes = fields.get("supersedes")
    return Header(
        technical_design_uuid=_text_or_none(fields.get("technical_design_uuid")),
        technical_design_slug=_text_or_none(fields.get("technical_design_slug")),
        product_slug=_text_or_none(fields.get("product_slug")),
        is_confirmed="ratified" in fields,
        read_at_commit=fields.get("read_at_commit"),
        realized_use_cases=fields.get("realized_use_cases"),
        made_under=fields.get("made_under"),
        owned_files=fields.get("owned_files"),
        superseded_uuids=tuple(
            reference["record_uuid"]
            for reference in (supersedes if isinstance(supersedes, list) else [])
            if isinstance(reference, dict) and isinstance(reference.get("record_uuid"), str)
        ),
    )


def _text_or_none(value: Any) -> str | None:
    return value if isinstance(value, str) else None


def split_sections(lines: tuple[str, ...], level: int) -> tuple[tuple[str, ...], tuple[Section, ...]]:
    """The lines before the first heading of this level, then each heading's text with the lines under it.

    Headings inside fenced code blocks are not headings.
    """
    marker = "#" * level + " "
    preamble: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    in_code_block = False
    for line in lines:
        if line.startswith(CODE_FENCE):
            in_code_block = not in_code_block
        if not in_code_block and line.startswith(marker):
            sections.append((line[len(marker) :].strip(), []))
        elif sections:
            sections[-1][1].append(line)
        else:
            preamble.append(line)
    return tuple(preamble), tuple((heading, tuple(body)) for heading, body in sections)


def read_field(line: str) -> Field | None:
    match = FIELD_LINE.match(line)
    return Field(match.group("label").strip(), match.group("value")) if match and match.group("value") else None
