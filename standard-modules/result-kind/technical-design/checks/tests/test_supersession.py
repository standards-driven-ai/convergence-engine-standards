from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design
from technical_design_checks.utils.supersession import resolve_supersession_chain


def design(uuid: str, supersedes: str | None = None) -> str:
    reference = f"supersedes:\n  - {{record_uuid: {supersedes}}}\n" if supersedes else ""
    return f"---\ntechnical_design_uuid: {uuid}\n{reference}---\n"


def test_a_chain_is_followed_newest_first() -> None:
    first, second, third = (
        parse_technical_design(design("a")),
        parse_technical_design(design("b", "a")),
        parse_technical_design(design("c", "b")),
    )

    earlier, unresolved = resolve_supersession_chain(third, (first, second))

    assert [version.header.technical_design_uuid for version in earlier] == ["b", "a"]
    assert unresolved is None


def test_a_missing_predecessor_and_a_cycle_are_named() -> None:
    looping = parse_technical_design(design("a", "b"))
    second = parse_technical_design(design("b", "a"))

    assert resolve_supersession_chain(parse_technical_design(design("c", "z")), ()) == ((), "z")
    earlier, unresolved = resolve_supersession_chain(second, (looping,))
    assert [version.header.technical_design_uuid for version in earlier] == ["a"]
    assert unresolved == "b"
