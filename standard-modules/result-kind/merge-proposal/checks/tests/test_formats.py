import pytest

from merge_proposal_checks.utils.formats import (
    is_full_commit,
    is_one_line_text,
    is_reference,
    is_slug,
    is_text,
    is_uuid,
    is_version,
    is_version_or_full_commit,
    is_web_address,
)

SHA1 = "3f9c2a1e5b7d4c6a8e0f1b2c3d4e5f6a7b8c9d0e"
SHA256 = "a" * 64


@pytest.mark.parametrize("value", ["x", "feature/pairings", " a "])
def test_is_text_accepts_a_non_empty_string(value: str) -> None:
    assert is_text(value)


@pytest.mark.parametrize("value", ["", "   ", 12, None, ["x"]])
def test_is_text_refuses_an_empty_string_and_anything_not_a_string(value: object) -> None:
    assert not is_text(value)


def test_is_one_line_text_refuses_a_second_line() -> None:
    assert is_one_line_text("dependency update")
    assert not is_one_line_text("dependency update\nand more")
    assert not is_one_line_text("")


@pytest.mark.parametrize("value", [SHA1, SHA256])
def test_is_full_commit_accepts_a_whole_sha1_or_sha256_name(value: str) -> None:
    assert is_full_commit(value)


@pytest.mark.parametrize("value", ["3f9c2a1", SHA1.upper(), SHA1 + "0", "g" * 40, "a" * 50, 1234567890])
def test_is_full_commit_refuses_an_abbreviated_uppercase_or_malformed_name(value: object) -> None:
    assert not is_full_commit(value)


@pytest.mark.parametrize("value", ["0.1.0", "1.2.0", "10.20.30"])
def test_is_version_accepts_major_minor_patch(value: str) -> None:
    assert is_version(value)


@pytest.mark.parametrize("value", ["1.2", "1.2.0-rc.1", "01.2.0", "v1.2.0", 1.2])
def test_is_version_refuses_anything_else(value: object) -> None:
    assert not is_version(value)


def test_is_version_or_full_commit_takes_either() -> None:
    assert is_version_or_full_commit("1.0.0")
    assert is_version_or_full_commit(SHA1)
    assert not is_version_or_full_commit("main")


def test_is_slug_takes_words_joined_by_hyphens() -> None:
    assert is_slug("http-apis")
    assert not is_slug("HTTP-APIs")
    assert not is_slug("http_apis")
    assert not is_slug("-http")


def test_is_reference_takes_kind_colon_slug() -> None:
    assert is_reference("guideline:dependencies-and-supply-chain")
    assert is_reference("backlog_item:a-gap")
    assert not is_reference("dependencies-and-supply-chain")
    assert not is_reference("guideline:")
    assert not is_reference("Guideline:x")


def test_is_uuid_takes_only_the_canonical_form() -> None:
    assert is_uuid("1b4e28ba-2fa1-4d3b-8a5f-6c2d9e0f7a31")
    assert not is_uuid("1B4E28BA-2FA1-4D3B-8A5F-6C2D9E0F7A31")
    assert not is_uuid("1b4e28ba2fa14d3b8a5f6c2d9e0f7a31")
    assert not is_uuid("not-a-uuid")
    assert not is_uuid(42)


def test_is_web_address_takes_https_and_http_with_something_after_the_scheme() -> None:
    assert is_web_address("https://git.example.org/team/example-app/pulls/12")
    assert is_web_address("http://git.example.org/12")
    assert not is_web_address("https://")
    assert not is_web_address("ssh://git.example.org/team/example-app.git")
    assert not is_web_address(12)
