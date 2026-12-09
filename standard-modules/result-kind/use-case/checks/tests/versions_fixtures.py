"""Use cases replacing the conforming example, for the versions check and the supersession chain."""

from tests.conftest import changed

FIRST_UUID = "9cc429e9-882f-4792-b73c-06b4232fbf3f"
SECOND_UUID = "1f0b8f5e-3a52-4c1e-9d8e-2b7f4a6c5d10"
THIRD_UUID = "6a2d9c41-7e3b-4f58-8a19-0c5e2b7d3f64"
SLUG_LINE = "use_case_slug: renew-a-library-loan\n"


def replacing_use_case(text: str, replacing_uuid: str, slug: str, superseded_uuid: str) -> str:
    return changed(
        text,
        (f"use_case_uuid: {FIRST_UUID}\n", f"use_case_uuid: {replacing_uuid}\n"),
        (
            SLUG_LINE,
            f"use_case_slug: {slug}\nsupersedes:\n  - {_reference(superseded_uuid)}\n",
        ),
    )


def _reference(record_uuid: str) -> str:
    return f'{{record_kind: use_case, record_uuid: {record_uuid}, record_title: "Renew a Library Loan"}}'
