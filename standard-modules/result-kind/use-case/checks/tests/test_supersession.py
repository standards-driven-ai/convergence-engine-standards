from tests.versions_fixtures import FIRST_UUID, SECOND_UUID, THIRD_UUID, replacing_use_case
from use_case_checks.services.check_use_case.parse_use_case import parse_use_case
from use_case_checks.utils.supersession import resolve_supersession_chain


def test_a_use_case_that_supersedes_none_has_an_empty_chain(conforming_text: str) -> None:
    chain = resolve_supersession_chain(parse_use_case(conforming_text), ())

    assert chain.superseded_use_cases == ()
    assert chain.unresolved_uuid is None


def test_the_chain_runs_newest_first(conforming_text: str) -> None:
    first = parse_use_case(conforming_text)
    second = parse_use_case(replacing_use_case(conforming_text, SECOND_UUID, "renew-a-library-loan-online", FIRST_UUID))
    third = parse_use_case(replacing_use_case(conforming_text, THIRD_UUID, "renew-a-library-loan-by-phone", SECOND_UUID))

    chain = resolve_supersession_chain(third, (first, second))

    assert chain.superseded_use_cases == (second, first)
    assert chain.unresolved_uuid is None


def test_a_missing_predecessor_is_reported_with_the_use_cases_found(conforming_text: str) -> None:
    second = parse_use_case(replacing_use_case(conforming_text, SECOND_UUID, "renew-a-library-loan-online", FIRST_UUID))
    third = parse_use_case(replacing_use_case(conforming_text, THIRD_UUID, "renew-a-library-loan-by-phone", SECOND_UUID))

    chain = resolve_supersession_chain(third, (second,))

    assert chain.superseded_use_cases == (second,)
    assert chain.unresolved_uuid == FIRST_UUID


def test_a_cycle_stops_at_the_repeated_uuid(conforming_text: str) -> None:
    second = parse_use_case(replacing_use_case(conforming_text, SECOND_UUID, "renew-a-library-loan-online", THIRD_UUID))
    third = parse_use_case(replacing_use_case(conforming_text, THIRD_UUID, "renew-a-library-loan-by-phone", SECOND_UUID))

    chain = resolve_supersession_chain(third, (second, third))

    assert chain.superseded_use_cases == (second,)
    assert chain.unresolved_uuid == THIRD_UUID
