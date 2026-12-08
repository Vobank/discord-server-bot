"""Тесты, которым не нужны токен Discord, сеть и GUI: config.py читает только JSON."""
import json
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ["BOT_SETTINGS"] = os.path.join(ROOT, "no-such-settings.json")  # только значения по умолчанию

import config  # noqa: E402  (BOT_SETTINGS must be set before the import)


def test_colour_accepts_hex_string_and_int():
    assert config.colour("#ff8800") == 0xFF8800
    assert config.colour("ff8800") == 0xFF8800
    assert config.colour(255) == 255


def test_merge_is_recursive_and_does_not_mutate():
    base = {"a": {"x": 1, "y": 2}, "b": 1}
    out = config._merge(base, {"a": {"y": 3}, "c": 4})
    assert out == {"a": {"x": 1, "y": 3}, "b": 1, "c": 4}
    assert base == {"a": {"x": 1, "y": 2}, "b": 1}


def test_tz_label(monkeypatch):
    monkeypatch.setattr(config, "TZ_LABEL", "МСК")
    assert config.tz("20:30") == "20:30 (МСК)"
    monkeypatch.setattr(config, "TZ_LABEL", "")
    assert config.tz("20:30") == "20:30"


def test_default_settings_load():
    data = config.load()
    for key in ("bot", "modules", "theme", "channels", "roles", "admin"):
        assert key in data
    assert config.TIMEZONE is not None


@pytest.mark.parametrize("name", ["settings.example.json", "rules.example.json"])
def test_example_json_is_valid(name):
    with open(os.path.join(ROOT, name), encoding="utf-8-sig") as f:
        assert json.load(f)
