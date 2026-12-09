"""Pure reader of a selected-modules lock: the standard modules in force where a design sits, each at its commit."""

from typing import Any

import yaml

from technical_design_checks.domain.model import LockedModule


def read_locked_modules(text: str) -> tuple[LockedModule, ...] | None:
    """Each module the lock pins; None when the text is not a lock this tool can read."""
    try:
        lock: Any = yaml.safe_load(text)
    except yaml.YAMLError:
        return None
    modules = lock.get("modules") if isinstance(lock, dict) else None
    if not isinstance(modules, list):
        return None
    return tuple(
        LockedModule(entry["module_slug"], entry["module_uuid"], entry["commit"])
        for entry in modules
        if isinstance(entry, dict) and all(isinstance(entry.get(key), str) for key in ("module_slug", "module_uuid", "commit"))
    )
