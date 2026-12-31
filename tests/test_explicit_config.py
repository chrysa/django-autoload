"""Explicit ``config=`` resolves at settings-build time, without ``django.conf.settings``.

Regression for #181: ``AUTOLOAD`` declared in the settings module being built is
ignored because ``settings.configured`` is False. Passing the same mapping
explicitly must be honoured.
"""

from __future__ import annotations

from pathlib import Path

from django_autoload import autodiscover_urls
from django_autoload import autoload_into
from django_autoload import discover_apps
from django_autoload import discover_components
from django_autoload import load_settings


def _config(tmp: Path, **extra: object) -> dict:
    return {"BASE_DIR": str(tmp), "ROOTS": ["apps"], **extra}


def test_discover_apps_honours_explicit_config(project_tree: Path) -> None:
    # conftest configures settings with AUTOLOAD={}: the config must come from the argument.
    assert sorted(discover_apps(config=_config(project_tree))) == [
        "apps.blog",
        "apps.shop",
    ]


def test_autoload_into_honours_explicit_config(project_tree: Path) -> None:
    installed = ["apps.blog"]
    autoload_into(installed, config=_config(project_tree))
    assert installed == ["apps.blog", "apps.shop"]


def test_autodiscover_urls_honours_explicit_config(project_tree: Path) -> None:
    cfg = _config(project_tree, URL_PATTERNS={"api": "api/urls.py"})
    assert len(autodiscover_urls("api", config=cfg)) == 1


def test_load_settings_honours_explicit_config(project_tree: Path) -> None:
    cfg = _config(project_tree, SETTINGS_DIRS=["settings/base"])
    assert load_settings(config=cfg) == {"MY_SETTING": 42}


def test_discover_components_honours_explicit_config(project_tree: Path) -> None:
    cfg = _config(project_tree, COMPONENTS=["signals"])
    assert "apps.blog.signals" in discover_components(config=cfg)
