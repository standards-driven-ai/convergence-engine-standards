from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.services.check_technical_design.parse_technical_design import parse_technical_design
from technical_design_checks.utils.checks.inputs import check_inputs
from tests.conftest import changed, located, variant

INPUTS = CheckCode.INPUTS.value
USE_CASE = "9cc429e9-882f-4792-b73c-06b4232fbf3f"
REFERENCE = f'  - {{record_kind: use_case, record_uuid: {USE_CASE}, record_title: "Renew a Library Loan"}}\n'
READ_AT = "read_at_commit: 4be0c9d1f2a3b4c5d6e7f8091a2b3c4d5e6f7081\n"
INPUTS_ROW = f"| Renew a Library Loan | {USE_CASE} | AC-1 to AC-10, QC-1, QC-2 |"
NOT_APPLICABLE_INPUTS = "Not applicable: the product's first design records its stack before any use case is designed."


def test_the_conforming_inputs_pass(conforming_text: str) -> None:
    assert check_inputs(parse_technical_design(conforming_text)) == []


def test_a_realized_use_case_not_named_in_inputs_is_reported(conforming_text: str) -> None:
    design = variant(conforming_text, (INPUTS_ROW, "| Renew a Library Loan | (see the header) | AC-1 to AC-10 |"))

    findings = check_inputs(design)

    assert located(findings) == [(INPUTS, "1. Inputs")]
    assert USE_CASE in findings[0].reason


def test_inputs_may_name_other_records_beside_the_use_cases(conforming_text: str) -> None:
    design = variant(conforming_text, (INPUTS_ROW, INPUTS_ROW + "\n\nAlso in force: the ruling 5037b601-7862-466e-ae99-4fa4a6cd6d0d."))

    assert check_inputs(design) == []


def test_a_reference_needs_a_read_point_when_the_design_has_none(conforming_text: str) -> None:
    without = changed(conforming_text, (READ_AT, ""))
    assert located(check_inputs(parse_technical_design(without))) == [(INPUTS, "realized_use_cases[0]")]

    for read_point in (
        "read_at_commit: 4be0c9d1f2a3b4c5d6e7f8091a2b3c4d5e6f7081",
        "read_after_change_uuid: f1ccf61c-7219-4df9-a761-6c0568a05f09",
    ):
        own = changed(without, ('record_title: "Renew a Library Loan"}', f'record_title: "Renew a Library Loan", {read_point}}}'))
        assert check_inputs(parse_technical_design(own)) == [], read_point


def test_inputs_that_apply_need_realized_use_cases(conforming_text: str) -> None:
    design = variant(conforming_text, ("realized_use_cases:\n" + REFERENCE, ""))

    assert located(check_inputs(design)) == [(INPUTS, "realized_use_cases")]


def test_not_applicable_inputs_pass_only_without_realized_use_cases(conforming_text: str) -> None:
    body = changed(
        conforming_text, (INPUTS_ROW, ""), ("| Use case | UUID | Criteria covered |\n| --- | --- | --- |\n", NOT_APPLICABLE_INPUTS)
    )
    assert located(check_inputs(parse_technical_design(body))) == [(INPUTS, "1. Inputs")]
    assert check_inputs(parse_technical_design(changed(body, ("realized_use_cases:\n" + REFERENCE, "")))) == []


def test_a_malformed_realized_list_is_left_to_the_kernel(conforming_text: str) -> None:
    design = variant(conforming_text, ("realized_use_cases:\n" + REFERENCE, "realized_use_cases: renew-a-library-loan\n"))

    assert located(check_inputs(design)) == [(INPUTS, "realized_use_cases")]


def test_an_empty_or_missing_inputs_part_is_left_to_the_parts_check(conforming_text: str) -> None:
    empty = variant(conforming_text, ("| Use case | UUID | Criteria covered |\n| --- | --- | --- |\n" + INPUTS_ROW + "\n", ""))
    missing = variant(
        conforming_text, ("## 1. Inputs\n\n| Use case | UUID | Criteria covered |\n| --- | --- | --- |\n" + INPUTS_ROW + "\n\n", "")
    )

    assert check_inputs(empty) == []
    assert check_inputs(missing) == []
