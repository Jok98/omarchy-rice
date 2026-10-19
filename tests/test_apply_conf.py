import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("apply_conf", ROOT / "script/apply_conf.py")
apply_conf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(apply_conf)


class ApplyConfigTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="rice-apply-test-")
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name) / "home"
        self.home.mkdir()
        self.backups = Path(self.temp.name) / "backups"

    def run_apply(self, *args):
        with contextlib.redirect_stdout(io.StringIO()):
            return apply_conf.main(["--home", str(self.home), *args])

    def apply_quattro(self):
        self.run_apply("--target", "quattro", "--backup-dir", str(self.backups), "--apply")
        return next(self.backups.iterdir())

    def test_default_is_a_read_only_preview(self):
        self.run_apply("--target", "quattro")
        self.assertEqual(list(self.home.iterdir()), [])
        self.assertFalse(self.backups.exists())

    def test_quattro_does_not_reintroduce_legacy_desktop_files(self):
        self.apply_quattro()
        self.assertTrue((self.home / ".config/hypr/hyprland.lua").is_file())
        self.assertFalse((self.home / ".config/hypr/hyprland.conf").exists())
        self.assertFalse((self.home / ".config/waybar").exists())
        self.assertFalse((self.home / ".config/hypr/hypridle.conf").exists())
        self.assertIn("shift+enter=csi:13;2u", (self.home / ".config/ghostty/config").read_text())
        self.assertTrue((self.home / ".config/omarchy/branding/about.txt").is_file())

    def test_generation_mismatch_fails_before_writing(self):
        version = self.home / ".local/share/omarchy/version"
        version.parent.mkdir(parents=True)
        version.write_text("3.8.5\n")
        with self.assertRaisesRegex(ValueError, "installed legacy"):
            self.run_apply("--target", "quattro", "--apply")
        self.assertFalse((self.home / ".config").exists())

    def test_auto_selects_legacy_without_quattro_files(self):
        version = self.home / ".local/share/omarchy/version"
        version.parent.mkdir(parents=True)
        version.write_text("3.8.5\n")
        self.run_apply("--apply")
        self.assertTrue((self.home / ".config/hypr/hyprland.conf").is_file())
        self.assertFalse((self.home / ".config/hypr/hyprland.lua").exists())

    def test_backup_and_restore_preserve_original_bytes_and_mode(self):
        old = self.home / ".config/ghostty/config"
        old.parent.mkdir(parents=True)
        old.write_bytes(b"personal terminal config\n")
        old.chmod(0o600)
        backup = self.apply_quattro()
        self.assertNotEqual(old.read_bytes(), b"personal terminal config\n")
        self.run_apply("--restore", str(backup), "--apply")
        self.assertEqual(old.read_bytes(), b"personal terminal config\n")
        self.assertEqual(old.stat().st_mode & 0o777, 0o600)
        self.assertFalse((self.home / ".config/hypr/hyprland.lua").exists())

    def test_restore_refuses_to_overwrite_subsequent_user_edits(self):
        backup = self.apply_quattro()
        edited = self.home / ".config/hypr/bindings.lua"
        edited.write_text("-- edited after deployment\n")
        with self.assertRaisesRegex(ValueError, "changed since apply"):
            self.run_apply("--restore", str(backup), "--apply")
        self.assertTrue((self.home / ".config/fastfetch/config.jsonc").is_file())
        self.assertEqual(edited.read_text(), "-- edited after deployment\n")

    def test_restore_validates_backup_integrity_before_any_write(self):
        old = self.home / ".config/ghostty/config"
        old.parent.mkdir(parents=True)
        old.write_text("previous\n")
        backup = self.apply_quattro()
        (backup / "files/.config/ghostty/config").write_text("damaged backup\n")
        before = old.read_bytes()
        with self.assertRaisesRegex(ValueError, "integrity"):
            self.run_apply("--restore", str(backup), "--apply")
        self.assertEqual(old.read_bytes(), before)

    def test_symlinked_parent_fails_without_touching_other_files(self):
        external = Path(self.temp.name) / "external"
        external.mkdir()
        (self.home / ".config").symlink_to(external, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symlinked destination"):
            self.apply_quattro()
        self.assertEqual(list(external.iterdir()), [])
        self.assertFalse(self.backups.exists())

    def test_file_symlink_is_replaced_without_following_and_can_be_restored(self):
        external = Path(self.temp.name) / "external.conf"
        external.write_text("external contents\n")
        target = self.home / ".config/ghostty/config"
        target.parent.mkdir(parents=True)
        target.symlink_to(external)
        backup = self.apply_quattro()
        self.assertFalse(target.is_symlink())
        self.assertEqual(external.read_text(), "external contents\n")
        self.run_apply("--restore", str(backup), "--apply")
        self.assertTrue(target.is_symlink())
        self.assertEqual(target.resolve(), external)

    def test_partial_apply_is_restorable(self):
        original = apply_conf.replace_file
        count = 0

        def fail_after_one(source, dest):
            nonlocal count
            count += 1
            if count == 2:
                raise OSError("simulated disk failure")
            original(source, dest)

        with patch.object(apply_conf, "replace_file", side_effect=fail_after_one):
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaisesRegex(OSError, "simulated"):
                    self.apply_quattro()
        backup = next(self.backups.iterdir())
        self.run_apply("--restore", str(backup), "--apply")
        self.assertEqual(list((self.home / ".config").rglob("*.*")), [])

    def test_second_apply_is_idempotent(self):
        self.apply_quattro()
        before = list(self.backups.iterdir())
        self.apply_quattro()
        self.assertEqual(list(self.backups.iterdir()), before)

    def test_manifest_cannot_escape_the_destination(self):
        backup = self.apply_quattro()
        manifest_path = backup / "manifest.json"
        manifest = json.loads(manifest_path.read_text())
        manifest["files"][0]["path"] = "../outside"
        manifest_path.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(ValueError, "Unsafe relative path"):
            self.run_apply("--restore", str(backup), "--apply")

    def test_shell_group_preserves_terminal_and_hyprland(self):
        terminal = self.home / ".config/ghostty/config"
        hyprland = self.home / ".config/hypr/bindings.lua"
        for path in (terminal, hyprland):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("keep this user configuration\n")
        self.run_apply("--target", "quattro", "--only", "shell", "--apply")
        self.assertTrue((self.home / ".config/omarchy/shell.json").is_file())
        self.assertTrue((self.home / ".config/omarchy/bar/modules/rice_workspaces.qml").is_file())
        for path in (terminal, hyprland):
            self.assertEqual(path.read_text(), "keep this user configuration\n")
        self.assertFalse((self.home / ".config/omarchy/branding").exists())

    def test_terminal_backup_restores_without_touching_later_shell_edits(self):
        terminal = self.home / ".config/ghostty/config"
        shell = self.home / ".config/omarchy/shell.json"
        terminal.parent.mkdir(parents=True)
        terminal.write_text("original terminal\n")
        self.run_apply("--target", "quattro", "--only", "terminal", "--backup-dir", str(self.backups), "--apply")
        backup = next(self.backups.iterdir())
        self.assertTrue((self.home / ".config/xdg-terminals.list").is_file())
        self.assertFalse((self.home / ".config/hypr").exists())
        self.assertFalse(shell.exists())
        shell.parent.mkdir(parents=True)
        shell.write_text('{"personal": "later edit"}\n')
        self.run_apply("--restore", str(backup), "--apply")
        self.assertEqual(terminal.read_text(), "original terminal\n")
        self.assertFalse((self.home / ".config/xdg-terminals.list").exists())
        self.assertEqual(shell.read_text(), '{"personal": "later edit"}\n')

    def test_hyprland_group_ignores_an_unselected_symlinked_shell_directory(self):
        external = Path(self.temp.name) / "external-shell"
        external.mkdir()
        (self.home / ".config").mkdir()
        shell = self.home / ".config/omarchy"
        shell.symlink_to(external, target_is_directory=True)
        self.run_apply("--target", "quattro", "--only", "hyprland", "--apply")
        self.assertTrue((self.home / ".config/hypr/hyprland.lua").is_file())
        self.assertTrue(shell.is_symlink())
        self.assertEqual(list(external.iterdir()), [])

    def test_multiple_groups_preserve_unselected_shared_configs(self):
        gtk = self.home / ".config/gtk-3.0/settings.ini"
        gtk.parent.mkdir(parents=True)
        gtk.write_text("keep personal GTK settings\n")
        self.run_apply("--target", "quattro", "--only", "hyprland", "--only", "terminal", "--apply")
        self.assertTrue((self.home / ".config/hypr/hyprland.lua").is_file())
        self.assertTrue((self.home / ".config/ghostty/config").is_file())
        self.assertFalse((self.home / ".config/omarchy").exists())
        self.assertFalse((self.home / ".config/fastfetch").exists())
        self.assertEqual(gtk.read_text(), "keep personal GTK settings\n")

    def test_legacy_shell_group_copies_waybar_only(self):
        self.run_apply("--target", "legacy", "--only", "shell", "--apply")
        self.assertTrue((self.home / ".config/waybar/config.jsonc").is_file())
        self.assertTrue((self.home / ".config/waybar/style.css").is_file())
        self.assertFalse((self.home / ".config/hypr").exists())
        self.assertFalse((self.home / ".config/ghostty").exists())

    def test_restore_rejects_group_selection_before_any_write(self):
        backup = self.apply_quattro()
        current = (self.home / ".config/ghostty/config").read_bytes()
        with self.assertRaisesRegex(ValueError, "--only cannot be combined with --restore"):
            self.run_apply("--restore", str(backup), "--only", "terminal", "--apply")
        self.assertEqual((self.home / ".config/ghostty/config").read_bytes(), current)
