"""The checks the technical-design definition states (definition.md § Checks)."""

from enum import StrEnum


class CheckCode(StrEnum):
    PARTS = "TECHNICAL_DESIGN_PARTS"
    INPUTS = "TECHNICAL_DESIGN_INPUTS"
    MADE_UNDER = "TECHNICAL_DESIGN_MADE_UNDER"
    OWNED_FILES = "TECHNICAL_DESIGN_OWNED_FILES"
    DEFERRALS = "TECHNICAL_DESIGN_DEFERRALS"
    OPEN_QUESTIONS = "TECHNICAL_DESIGN_OPEN_QUESTIONS"
