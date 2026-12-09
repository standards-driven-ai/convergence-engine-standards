"""Reading each source's stored material: the record, file or capture its locator names, in the repository.

Effect: reads the repository's files. A source is checked only against what is stored; nothing is fetched here
(definition.md § Closed-question, on `USE_CASE_SOURCE_SUPPORTS`).
"""

import os
from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path

import yaml

from use_case_checks.domain.closed_questions import SourceMaterial
from use_case_checks.utils.locators import Locator, LocatorKind

STORED_SUFFIXES = frozenset({".md", ".yaml", ".yml"})
SKIPPED_DIRECTORIES = frozenset({"node_modules", "__pycache__"})
LARGEST_STORED_FILE = 2_000_000  # bytes; larger files are not read for their header
CONTENT_PATH_FIELD = "content_path"  # a capture's descriptor may name the file holding the bytes as fetched, beside it
ACTOR_FIELD_MARK = "_by_"  # `supplied_by_member_uuid` names an actor, not the record


@dataclass(frozen=True, slots=True)
class StoredIndex:
    """Where each stored record (by any `{kind}_uuid` in its header) and each stored capture (by its `source` URL) is.

    A capture is a file whose header's `source` holds the URL, or `{url, …}`; its text is the content, unless its header's
    `content_path` names the file beside it that holds the bytes as fetched.
    """

    records: Mapping[str, Path]
    captures: Mapping[str, Path]


def index_stored_material(root: Path) -> StoredIndex:
    records: dict[str, Path] = {}
    captures: dict[str, Path] = {}
    for path in _candidate_files(root):
        header = _header(path)
        for key, value in header.items():
            if isinstance(key, str) and key.endswith("_uuid") and ACTOR_FIELD_MARK not in key and isinstance(value, str):
                records.setdefault(value, path)
        url = _captured_url(header.get("source"))
        if url:
            captures.setdefault(url, path)
    return StoredIndex(records, captures)


def read_source_material(locator: Locator | None, root: Path, index: StoredIndex) -> SourceMaterial:
    if locator is None:
        return SourceMaterial(None, "its locator names nothing that can be read")
    if locator.kind is LocatorKind.RECORD:
        path = index.records.get(locator.value)
        missing = f"no record `{locator.value}` is stored in the repository"
    elif locator.kind is LocatorKind.URL:
        path = index.captures.get(locator.value)
        missing = f"no capture of {locator.value} is stored in the repository"
    else:
        candidate = (root / locator.value).resolve()
        path = candidate if candidate.is_relative_to(root.resolve()) and candidate.is_file() else None
        missing = f"`{locator.value}` is not stored in the repository"
    if path is None:
        return SourceMaterial(None, missing)
    if locator.kind is LocatorKind.URL:
        content = _header(path).get(CONTENT_PATH_FIELD)
        if isinstance(content, str):
            path = (path.parent / content).resolve()
            if not path.is_relative_to(root.resolve()):
                return SourceMaterial(None, f"the capture of {locator.value} names content outside the repository")
    try:
        return SourceMaterial(path.read_text(encoding="utf-8"), "")
    except (OSError, UnicodeDecodeError) as error:
        return SourceMaterial(None, f"{path.name} cannot be read: {error}")


def _candidate_files(root: Path) -> Iterator[Path]:
    for directory, subdirectories, file_names in os.walk(root):
        subdirectories[:] = sorted(name for name in subdirectories if not name.startswith(".") and name not in SKIPPED_DIRECTORIES)
        for name in sorted(file_names):
            path = Path(directory) / name
            if path.suffix in STORED_SUFFIXES and path.stat().st_size <= LARGEST_STORED_FILE:
                yield path


def _header(path: Path) -> dict[object, object]:
    """A Markdown file's front matter, or a YAML file's top level; empty when there is none or it is not YAML."""
    try:
        text = path.read_text(encoding="utf-8")
        if path.suffix == ".md":
            lines = text.splitlines()
            if not lines or lines[0].strip() != "---" or "---" not in (line.strip() for line in lines[1:]):
                return {}
            text = "\n".join(lines[1 : 1 + [line.strip() for line in lines[1:]].index("---")])
        loaded = yaml.safe_load(text)
    except OSError, UnicodeDecodeError, yaml.YAMLError:
        return {}
    return loaded if isinstance(loaded, dict) else {}


def _captured_url(source: object) -> str | None:
    """The URL a stored capture records as its `source`: the field itself, or its `url`."""
    if isinstance(source, str) and source.startswith(("http://", "https://")):
        return source
    if isinstance(source, dict) and isinstance(source.get("url"), str):
        return str(source["url"])
    return None
