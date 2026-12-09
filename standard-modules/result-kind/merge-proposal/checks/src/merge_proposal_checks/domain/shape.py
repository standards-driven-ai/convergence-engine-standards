"""The result's shape and closed vocabularies (definition.md § The Result)."""

from collections.abc import Mapping

TOP_LEVEL_FIELDS = ("repository", "proposal", "head", "base", "implements", "checked_against", "checks", "state")

# Each field that holds named sub-fields: those always present, then those present only where they apply.
REQUIRED_SUB_FIELDS: Mapping[str, tuple[str, ...]] = {
    "repository": ("clone",),
    "proposal": ("id", "address"),
    "head": ("branch", "commit"),
    "base": ("branch", "commit"),
    "checked_against": ("kernel", "standards"),
    "state": ("status",),
}
OPTIONAL_SUB_FIELDS: Mapping[str, tuple[str, ...]] = {
    "repository": ("workspace_reference",),
    "state": ("merge_commit",),
}

CHECKS_FIELD = "checks"
CHECK_ENTRY_FIELDS = ("check", "outcome")

IMPLEMENTS_FIELD = "implements"
DESIGN_WORK_FIELDS = ("design_uuid", "fulfils")
UPKEEP_FIELDS = ("standard", "scope")
# A standard module, cited by UUID, slug and version, in `implements.standard` and each `checked_against.standards` entry.
STANDARD_CITATION_FIELDS = ("module_uuid", "module_slug", "version")

OUTCOMES = ("passed", "failed")
STATUSES = ("draft", "open", "merged", "closed")
MERGED_STATUS = "merged"
