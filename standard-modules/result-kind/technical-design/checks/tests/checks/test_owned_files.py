from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design
from technical_design_checks.utils.checks.owned_files import check_owned_files
from tests.conftest import located, variant

OWNED = CheckCode.OWNED_FILES.value
PREFIX = "products/library-catalogue/designs/library-catalogue-system/"
CONTRACT = "contracts/loans.v1.openapi.yaml"
TESTS = "test-specifications/unit-loans.md"
FOLDER = (CONTRACT, TESTS)
LISTED = f"owned_files:\n  - {PREFIX}{CONTRACT}\n  - {PREFIX}{TESTS}\n"


def test_the_conforming_files_pass(conforming_text: str) -> None:
    assert check_owned_files(parse_technical_design(conforming_text), FOLDER) == []


def test_a_design_with_no_other_files_needs_no_list(conforming_text: str) -> None:
    assert check_owned_files(variant(conforming_text, (LISTED, "")), ()) == []


def test_a_file_in_the_folder_not_listed_is_reported(conforming_text: str) -> None:
    findings = check_owned_files(parse_technical_design(conforming_text), (*FOLDER, "events/events.md"))

    assert located(findings) == [(OWNED, "events/events.md")]


def test_an_unlisted_folder_is_reported_file_by_file_when_owned_files_is_absent(conforming_text: str) -> None:
    assert located(check_owned_files(variant(conforming_text, (LISTED, "")), FOLDER)) == [(OWNED, CONTRACT), (OWNED, TESTS)]


def test_a_listed_file_the_folder_lacks_is_reported(conforming_text: str) -> None:
    findings = check_owned_files(parse_technical_design(conforming_text), (CONTRACT,))

    assert located(findings) == [(OWNED, TESTS)]
    assert "holds no such file" in findings[0].reason


def test_a_path_outside_the_folder_the_record_itself_and_a_repeat_are_reported(conforming_text: str) -> None:
    design = variant(
        conforming_text,
        (
            LISTED,
            LISTED + f"  - products/library-catalogue/designs/other/{CONTRACT}\n  - {PREFIX}technical-design.md\n  - {PREFIX}{TESTS}\n",
        ),
    )

    findings = check_owned_files(design, FOLDER)

    assert located(findings) == [
        (OWNED, f"products/library-catalogue/designs/other/{CONTRACT}"),
        (OWNED, "technical-design.md"),
        (OWNED, TESTS),
    ]
    assert [finding.reason.split(",")[0] for finding in findings][2] == "is listed more than once"


def test_an_owned_file_named_by_no_part_is_reported(conforming_text: str) -> None:
    design = variant(conforming_text, (f"in `{TESTS}`, each", "in the test specifications, each"), (f"| `{TESTS}` |", "| the tests |"))

    findings = check_owned_files(design, FOLDER)

    assert located(findings) == [(OWNED, TESTS)]
    assert "named by no part" in findings[0].reason


def test_a_list_that_is_not_of_paths_is_reported(conforming_text: str) -> None:
    design = variant(conforming_text, (LISTED, "owned_files: contracts\n"))

    assert located(check_owned_files(design, FOLDER)) == [(OWNED, "owned_files")]


def test_without_product_or_slug_the_folder_cannot_be_named(conforming_text: str) -> None:
    design = variant(conforming_text, ("product_slug: library-catalogue\n", ""))

    assert check_owned_files(design, ("anything.md",)) == []
