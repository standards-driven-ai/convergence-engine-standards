"""TECHNICAL_DESIGN_OWNED_FILES: owned_files lists exactly the other files in the design's folder, each named by a part."""

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.model import Finding, TechnicalDesign
from technical_design_checks.domain.vocabulary import BACKTICKED, DESIGN_FILE_NAME, design_folder

OWNED_FILES = "owned_files"


def check_owned_files(design: TechnicalDesign, folder_files: tuple[str, ...]) -> list[Finding]:
    header = design.header
    if header.product_slug is None or header.technical_design_slug is None:
        return []  # the kernel's lint reports the missing field, and without it the folder cannot be named
    listed = header.owned_files if header.owned_files is not None else []
    if not isinstance(listed, list) or not all(isinstance(path, str) for path in listed):
        return [Finding(CheckCode.OWNED_FILES, OWNED_FILES, "is not a list of repository paths")]
    prefix = design_folder(header.product_slug, header.technical_design_slug) + "/"
    findings: list[Finding] = []
    inside: list[str] = []
    for path in listed:
        if not path.startswith(prefix):
            findings.append(Finding(CheckCode.OWNED_FILES, path, f"is not inside the design's folder, `{prefix}`"))
            continue
        relative = path.removeprefix(prefix)
        if relative == DESIGN_FILE_NAME:
            findings.append(Finding(CheckCode.OWNED_FILES, relative, "is the design's own record, not a file it owns"))
        elif relative in inside:
            findings.append(Finding(CheckCode.OWNED_FILES, relative, "is listed more than once"))
        elif relative not in folder_files:
            findings.append(Finding(CheckCode.OWNED_FILES, relative, "is listed, but the design's folder holds no such file"))
        else:
            inside.append(relative)
    findings.extend(
        Finding(CheckCode.OWNED_FILES, relative, "is in the design's folder but not listed in owned_files")
        for relative in folder_files
        if relative not in inside
    )
    named = {text for part in design.parts for text in BACKTICKED.findall(part.text)}
    findings.extend(
        Finding(CheckCode.OWNED_FILES, relative, "is named by no part; the part it serves names it by its path in the folder")
        for relative in inside
        if relative not in named
    )
    return findings
