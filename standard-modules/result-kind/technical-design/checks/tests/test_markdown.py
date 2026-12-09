import pytest

from technical_design_checks.domain.errors import TechnicalDesignUnreadableError
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_part, parse_technical_design
from technical_design_checks.utils.lock import read_locked_modules
from technical_design_checks.utils.markdown import read_field, read_header, split_front_matter, split_sections


@pytest.mark.parametrize(
    ("text", "reason"),
    [("# no header\n", "does not start"), ("---\ntitle: x\n", "no closing"), ("", "does not start")],
)
def test_a_file_without_a_closed_header_is_unreadable(text: str, reason: str) -> None:
    with pytest.raises(TechnicalDesignUnreadableError, match=reason):
        split_front_matter(text)


@pytest.mark.parametrize(("front_matter", "reason"), [("title: [unclosed", "not YAML"), ("- a\n- list", "not a mapping")])
def test_a_header_that_is_not_a_mapping_is_unreadable(front_matter: str, reason: str) -> None:
    with pytest.raises(TechnicalDesignUnreadableError, match=reason):
        read_header(front_matter)


def test_the_header_keeps_only_well_formed_superseded_uuids() -> None:
    header = read_header("supersedes:\n  - {record_uuid: abc}\n  - not a reference\n  - {record_uuid: 7}\ntechnical_design_slug: 3")

    assert header.superseded_uuids == ("abc",)
    assert header.technical_design_slug is None
    assert not header.is_confirmed


def test_headings_inside_code_fences_are_not_sections() -> None:
    preamble, sections = split_sections(("intro", "## 1. Inputs", "```", "## not a part", "```", "## 2. Responsibilities"), level=2)

    assert preamble == ("intro",)
    assert [name for name, _ in sections] == ["1. Inputs", "2. Responsibilities"]


def test_a_field_line_needs_a_value() -> None:
    assert read_field("- **Target:** a thing") is not None
    assert read_field("- **Target:**") is None
    assert read_field("Target: a thing") is None


def test_a_part_reads_its_entries_and_written_lines() -> None:
    part = parse_part("13. Deferred Scope", ("", "Preamble.", "", "### DS-1: X", "", "- **Target:** t", "not a field"))

    assert part.lines == ("Preamble.", "### DS-1: X", "- **Target:** t", "not a field")
    assert [entry.heading for entry in part.entries] == ["DS-1: X"]
    assert part.entries[0].values_of("Target") == ("t",)


def test_the_first_of_a_repeated_part_is_the_one_read() -> None:
    design = parse_technical_design("---\ntitle: x\n---\n\n## 24. Glossary\n\nFirst.\n\n## 24. Glossary\n\nSecond.\n")

    part = design.part("24. Glossary")
    assert part is not None and part.lines == ("First.",)
    assert design.part("25. Stack") is None


def test_a_lock_is_read_entry_by_entry() -> None:
    text = "modules:\n- {module_slug: a, module_uuid: u, commit: c}\n- {module_slug: b}\n- not a module\n"

    modules = read_locked_modules(text)

    assert modules is not None and [module.module_slug for module in modules] == ["a"]
    assert read_locked_modules("[") is None
    assert read_locked_modules("modules: 3") is None
