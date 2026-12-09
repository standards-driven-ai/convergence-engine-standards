"""The tool's copies of the kind's declared values agree with record-kinds.yaml and module.yaml, their one home."""

from typing import Any

import yaml

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.vocabulary import DESIGN_FILE_NAME, PART_ORDER, design_folder
from tests.conftest import MODULE_ROOT


def declared_kind() -> dict[str, Any]:
    declaration = yaml.safe_load((MODULE_ROOT / "record-kinds.yaml").read_text(encoding="utf-8"))
    kind: dict[str, Any] = declaration["kinds"][0]
    return kind


def test_the_parts_are_the_declared_sections_in_order() -> None:
    assert list(PART_ORDER) == declared_kind()["sections"]


def test_the_design_folder_and_file_are_the_declared_home() -> None:
    home = f"{design_folder('{product_slug}', '{slug}')}/{DESIGN_FILE_NAME}"

    assert declared_kind()["homes"] == [home]


def test_the_check_codes_are_the_manifest_check_ids() -> None:
    manifest = yaml.safe_load((MODULE_ROOT / "module.yaml").read_text(encoding="utf-8"))
    (provider,) = manifest["provides"]["check_providers"]

    assert [code.value for code in CheckCode] == provider["check_ids"]
