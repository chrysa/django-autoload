"""App discovery: locate app packages and build ``INSTALLED_APPS`` entries."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .conf import dotted_path
from .conf import get_base_dir
from .conf import get_config
from .conf import get_roots


def discover_app_markers(*, config: dict[str, Any] | None = None) -> list[Path]:
    """Return the sorted list of app-marker files found under the scan roots.

    ``config`` overrides ``settings.AUTOLOAD`` (see :func:`get_config`); pass the
    mapping explicitly when calling from the settings module being built.
    """
    marker = get_config(config)["APP_MARKER"]
    found: list[Path] = []
    for root in get_roots(config):
        if root.exists():
            found.extend(root.glob(f"**/{marker}"))
    return sorted(set(found))


def discover_apps(*, config: dict[str, Any] | None = None) -> list[str]:
    """Return importable dotted paths of every discovered app package.

    Suitable for extending ``INSTALLED_APPS``::

        from django_autoload import discover_apps
        AUTOLOAD = {"ROOTS": ["apps"]}
        INSTALLED_APPS = [*DJANGO_APPS, *discover_apps(config=AUTOLOAD)]
    """
    base = get_base_dir(config)
    apps: list[str] = []
    for marker_file in discover_app_markers(config=config):
        dotted = dotted_path(marker_file.parent, base=base)
        if dotted and dotted not in apps:
            apps.append(dotted)
    return apps


def autoload_into(
    installed_apps: list[str], *, config: dict[str, Any] | None = None
) -> list[str]:
    """Append discovered apps to ``installed_apps`` in place, skipping duplicates."""
    for app in discover_apps(config=config):
        if app not in installed_apps:
            installed_apps.append(app)
    return installed_apps
