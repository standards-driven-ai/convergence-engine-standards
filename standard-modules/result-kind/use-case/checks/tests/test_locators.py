"""What each permitted locator form names (definition.md § Sources)."""

import pytest

from use_case_checks.utils.locators import Locator, LocatorKind, locate

UUID = "3c6a3a26-0f31-4e0d-bd61-3bcfdcee5ff4"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (f"request: request record `{UUID}`", Locator(LocatorKind.RECORD, UUID)),
        (f'ruling: {{record_kind: decision, record_uuid: {UUID}, record_title: "A ruling"}}', Locator(LocatorKind.RECORD, UUID)),
        ("ruling: https://example.org/a/b", Locator(LocatorKind.URL, "https://example.org/a/b")),
        ("supplied-result: `results/one.md`", Locator(LocatorKind.PATH, "results/one.md")),
        ("request: the member's statement of 2026-11-30 in `notes/one.md`", Locator(LocatorKind.PATH, "notes/one.md")),
        ("request: the member's statement of 2026-11-30 at https://example.org/s", Locator(LocatorKind.URL, "https://example.org/s")),
        ("request: the member's statement of 2026-11-30 at the desk", None),
        ("request: a conversation", None),
        ("no type here", None),
    ],
)
def test_locate(text: str, expected: Locator | None) -> None:
    assert locate(text) == expected
