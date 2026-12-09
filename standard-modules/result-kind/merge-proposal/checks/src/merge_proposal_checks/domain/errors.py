"""The tool's error vocabulary."""


class MergeProposalUnreadableError(Exception):
    """A file that cannot be read as a merge-proposal result at all: missing, not text, not YAML, or not one mapping."""
