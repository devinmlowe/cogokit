"""Tests for the command palette provider."""

from cogopro.config.keybindings import ACTION_DESCRIPTIONS, DEFAULT_BINDINGS
from cogopro.tui.commands import (
    SCREEN_COMMANDS,
    SETTINGS_COMMANDS,
    COGOProCommands,
)


class TestCommandRegistry:
    """Test that command registries are complete and consistent."""

    def test_screen_commands_count(self):
        """All 20 navigable screens are registered."""
        assert len(SCREEN_COMMANDS) == 20

    def test_screen_commands_have_valid_tuples(self):
        for entry in SCREEN_COMMANDS:
            assert len(entry) == 4
            display_name, module_path, class_name, category = entry
            assert display_name
            assert module_path.startswith("cogopro.tui.screens.")
            assert class_name.endswith("Screen")
            assert category

    def test_screen_commands_importable(self):
        """Every screen class in the registry can be imported."""
        import importlib

        for display_name, module_path, class_name, _category in SCREEN_COMMANDS:
            mod = importlib.import_module(module_path)
            cls = getattr(mod, class_name)
            assert cls is not None, f"Cannot import {class_name} from {module_path}"

    def test_settings_commands_have_valid_tuples(self):
        for entry in SETTINGS_COMMANDS:
            assert len(entry) == 4
            display_name, config_key, value, category = entry
            assert display_name
            assert "." in config_key
            assert category == "Settings"

    def test_no_duplicate_screen_classes(self):
        classes = [(m, c) for _, m, c, _ in SCREEN_COMMANDS]
        assert len(classes) == len(set(classes))


class TestKeybindingRegistration:
    """Test that command_palette is registered in the keybinding system."""

    def test_command_palette_in_defaults(self):
        assert "command_palette" in DEFAULT_BINDINGS
        assert DEFAULT_BINDINGS["command_palette"] == "ctrl+p"

    def test_command_palette_in_descriptions(self):
        assert "command_palette" in ACTION_DESCRIPTIONS
        desc, category = ACTION_DESCRIPTIONS["command_palette"]
        assert "command palette" in desc.lower()
        assert category == "App"


class TestCOGOProCommands:
    """Test the Provider subclass directly."""

    def test_provider_is_subclass(self):
        from textual.command import Provider

        assert issubclass(COGOProCommands, Provider)
