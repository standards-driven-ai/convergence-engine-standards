import pytest

from use_case_checks.domain.errors import UseCaseUnreadableError
from use_case_checks.domain.model import Bullet, Field, Step
from use_case_checks.utils.markdown import (
    read_bullet,
    read_closing_tags,
    read_field,
    read_header,
    read_source,
    read_step,
    read_trigger,
    split_front_matter,
    split_sections,
)


def test_split_front_matter_separates_header_and_body() -> None:
    assert split_front_matter("---\na: 1\n---\n# Title\n") == ("a: 1", "# Title")


@pytest.mark.parametrize("text", ["", "# Title\n", "---\na: 1\n"])
def test_split_front_matter_refuses_a_file_without_a_header(text: str) -> None:
    with pytest.raises(UseCaseUnreadableError):
        split_front_matter(text)


def test_read_header_reads_identity_confirmation_and_supersession() -> None:
    header = read_header(
        "use_case_uuid: u2\nuse_case_slug: s-replacing\nratified: {member_uuid: m}\n"
        'supersedes:\n  - {record_kind: use_case, record_uuid: u1, record_title: "T"}\n  - not a reference\n'
    )

    assert (header.use_case_uuid, header.use_case_slug, header.is_confirmed, header.superseded_uuids) == (
        "u2",
        "s-replacing",
        True,
        ("u1",),
    )


def test_read_header_of_a_draft_that_supersedes_none() -> None:
    header = read_header("use_case_uuid: 7\ntitle: T\n")

    assert (header.use_case_uuid, header.use_case_slug, header.is_confirmed, header.superseded_uuids) == (None, None, False, ())


@pytest.mark.parametrize("front_matter", ["a: [", "- a list", "just text"])
def test_read_header_refuses_what_is_not_a_mapping_of_fields(front_matter: str) -> None:
    with pytest.raises(UseCaseUnreadableError):
        read_header(front_matter)


def test_split_sections_ignores_headings_in_code_blocks() -> None:
    lines = ("intro", "## One", "a", "```markdown", "## Not a heading", "```", "## Two", "b")

    preamble, sections = split_sections(lines, level=2)

    assert preamble == ("intro",)
    assert sections == (("One", ("a", "```markdown", "## Not a heading", "```")), ("Two", ("b",)))


def test_split_sections_at_level_three_leaves_level_two_alone() -> None:
    assert split_sections(("## Part", "### A1. Flow", "x"), level=3) == (("## Part",), (("A1. Flow", ("x",)),))


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("3. The catalogue renews. [S2]", Step(3, "The catalogue renews.", ("S2",))),
        ("1. Chooses. [S1, S3]", Step(1, "Chooses.", ("S1", "S3"))),
        ("2. No tag here.", Step(2, "No tag here.", None)),
        ("- not a step", None),
    ],
)
def test_read_step(line: str, expected: Step | None) -> None:
    assert read_step(line) == expected


def test_read_bullet_and_trigger_and_source() -> None:
    assert read_bullet("- Signed in. [S1]") == Bullet("Signed in.", None, ("S1",))
    assert read_bullet("Signed in.") is None
    assert read_trigger("- **T2** Opens the page. [S1]") == Bullet("Opens the page.", "T2", ("S1",))
    assert read_trigger("- **T0** Opens the page.") is None
    assert read_source("- **S1** request: `x/y.md`") == Bullet("request: `x/y.md`", "S1", None)
    assert read_source("- S1 request") is None


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("- **Given** a loan", Field("Given", "a loan")),
        ("- **Covers:** Main, A1", Field("Covers", "Main, A1")),
        ("- **Target:**", None),
        ("- plain bullet", None),
    ],
)
def test_read_field(line: str, expected: Field | None) -> None:
    assert read_field(line) == expected


def test_read_closing_tags_reads_the_last_written_line() -> None:
    assert read_closing_tags(("A goal,", "kept longer. [S1, S2]", "")) == ("S1", "S2")
    assert read_closing_tags(("A goal. [S1]", "and more.")) is None
    assert read_closing_tags(()) is None
