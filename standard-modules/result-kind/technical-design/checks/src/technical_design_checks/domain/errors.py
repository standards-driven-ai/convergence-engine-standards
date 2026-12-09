"""The tool's error vocabulary."""


class TechnicalDesignUnreadableError(Exception):
    """A file that cannot be read as a technical design at all: missing, not text, or without a readable header."""
