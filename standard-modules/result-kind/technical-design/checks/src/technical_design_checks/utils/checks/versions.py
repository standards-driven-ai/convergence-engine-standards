"""TECHNICAL_DESIGN_VERSIONS: a later version's slug and product follow from the version it supersedes."""

from technical_design_checks.domain.check_codes import CheckCode
from technical_design_checks.domain.model import Finding, TechnicalDesign

SUPERSEDES = "supersedes"


def check_versions(design: TechnicalDesign, earlier_versions: tuple[TechnicalDesign, ...], unresolved_uuid: str | None) -> list[Finding]:
    if not design.header.superseded_uuids:
        return []
    if unresolved_uuid is not None:
        return [Finding(CheckCode.VERSIONS, SUPERSEDES, f"names {unresolved_uuid}, and no design beside this one has that UUID")]
    findings: list[Finding] = []
    first_slug = earlier_versions[-1].header.technical_design_slug
    expected_slug = f"{first_slug}-v{len(earlier_versions) + 1}"
    if design.header.technical_design_slug != expected_slug:
        findings.append(
            Finding(CheckCode.VERSIONS, "technical_design_slug", f"is `{design.header.technical_design_slug}`, not `{expected_slug}`")
        )
    predecessor_product = earlier_versions[0].header.product_slug
    if design.header.product_slug != predecessor_product:
        findings.append(
            Finding(
                CheckCode.VERSIONS,
                "product_slug",
                f"is `{design.header.product_slug}`; the version it supersedes is `{predecessor_product}`",
            )
        )
    return findings
