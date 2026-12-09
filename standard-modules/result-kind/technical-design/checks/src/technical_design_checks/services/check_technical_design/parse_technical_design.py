"""Composed: a design's text read into the domain model, part by part."""

from technical_design_checks.domain.model import Entry, Part, TechnicalDesign
from technical_design_checks.domain.vocabulary import PART_ORDER
from technical_design_checks.utils.markdown import read_field, read_header, split_front_matter, split_sections


def parse_technical_design(text: str) -> TechnicalDesign:
    front_matter, body = split_front_matter(text)
    _, sections = split_sections(tuple(body.splitlines()), level=2)
    first_of_each = {name: lines for name, lines in reversed(sections) if name in PART_ORDER}
    parts = tuple(parse_part(name, first_of_each[name]) for name in PART_ORDER if name in first_of_each)
    return TechnicalDesign(read_header(front_matter), tuple(name for name, _ in sections), parts)


def parse_part(name: str, lines: tuple[str, ...]) -> Part:
    written = tuple(line.rstrip() for line in lines if line.strip())
    _, subsections = split_sections(lines, level=3)
    entries = tuple(
        Entry(heading, tuple(field for line in entry_lines if (field := read_field(line.rstrip())))) for heading, entry_lines in subsections
    )
    return Part(name, written, entries)
