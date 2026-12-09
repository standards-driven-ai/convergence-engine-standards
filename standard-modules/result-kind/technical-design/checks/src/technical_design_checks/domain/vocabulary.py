"""The definition's fixed values: the parts in order, the forms of their entries, and the forms of header values."""

import re

DESIGN_FILE_NAME = "technical-design.md"

INPUTS = "1. Inputs"
DEFERRED_SCOPE = "13. Deferred Scope"
OPEN_QUESTIONS = "14. Open Questions"
STACK = "25. Stack"

PART_ORDER = (
    INPUTS,
    "2. Responsibilities",
    "3. Responsibility Inventory",
    "4. Execution Order and Timing",
    "5. Where Managers Sit",
    "6. Data",
    "7. Contracts",
    "8. Validation",
    "9. User Experience and Interface",
    "10. Infrastructure",
    "11. Migration Plan",
    "12. Test Specifications",
    DEFERRED_SCOPE,
    OPEN_QUESTIONS,
    "15. System Context",
    "16. Quality Targets",
    "17. Capacity and Cost",
    "18. Dependencies and Their Failures",
    "19. Security and Privacy",
    "20. Observability",
    "21. Rollout and Rollback",
    "22. Design Choices",
    "23. Risks and Accepted Debt",
    "24. Glossary",
    STACK,
)
# Parts that list items and may hold `None.` when the design has none; every other part holds its content or states
# that it does not apply, with its reason.
PARTS_MAY_HOLD_NONE = frozenset({DEFERRED_SCOPE, OPEN_QUESTIONS, "22. Design Choices", "23. Risks and Accepted Debt"})
# Parts that every design holds: a listing part with nothing to list holds `None.`, and every design records its stack.
PARTS_ALWAYS_APPLICABLE = PARTS_MAY_HOLD_NONE | {STACK}
NONE_MARKER = "None."
# A part that does not apply opens with `Not applicable: {reason}`; any other opening with these words lacks its reason.
NOT_APPLICABLE = re.compile(r"^Not applicable\b(?::[ \t]*(?P<reason>\S.*))?")

DEFERRAL_HEADING = re.compile(r"^DS-(?P<number>[1-9][0-9]*): (?P<name>\S.*)$")
QUESTION_HEADING = re.compile(r"^Q-(?P<number>[1-9][0-9]*): (?P<name>\S.*)$")
DEFERRAL_FIELDS = ("Target", "Reopens when", "Gap meanwhile")
QUESTION_FIELDS = ("Affects", "Proposal", "Settles it")
AFFECTS = "Affects"
AFFECTS_NOTHING = "None"
FIELD_LINE = re.compile(r"^- \*\*(?P<label>[^*]+):\*\*(?: (?P<value>.*\S))?\s*$")

UUID_TEXT = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
UUID_VALUE = re.compile(rf"^{UUID_TEXT.pattern}$")
SLUG_VALUE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
BACKTICKED = re.compile(r"`([^`]+)`")

MODULE_ENTRY_KEYS = ("module_slug", "module_uuid", "version")
ENGINE_ENTRY_KEYS = ("engine_slug", "engine_uuid", "version")
RELEASE_VERSION = re.compile(r"^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)$")
READ_POINT_KEYS = ("read_at_commit", "read_after_change_uuid")
LOCK_FILE_NAME = "selected-modules.lock"
REPOSITORY_MARKER = ".git"


def design_folder(product_slug: str, technical_design_slug: str) -> str:
    """The design's folder as a repository path (definition.md § Home and Owned Files)."""
    return f"products/{product_slug}/designs/{technical_design_slug}"
