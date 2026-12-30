import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import call, patch


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("apply_conf", ROOT / "script/apply_conf.py")
config = importlib.util.module_from_spec(spec)
spec.loader.exec_module(config)


class ServerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.run_command = self.enterContext(patch.object(config.subprocess, "run"))

    def test_server_is_opt_in_and_cannot_mix_with_desktop_options(self):
        with patch.object(config, "apply_server", return_value=0) as server:
            config.main(["--only", "server"])
            server.assert_called_once_with(Path("/"), False)
            for option in (["--home", str(self.root)], ["--only", "shell"],
                           ["--backup-dir", "unused"], ["--restore", "unused"]):
                with self.subTest(option=option), contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit):
                        config.main(["--only", "server", "--apply", *option])
            server.assert_called_once()
        self.assertNotIn("server", config.CONFIG_GROUPS)

    def test_preview_install_and_repeat_in_isolated_root(self):
        config.apply_server(self.root, False)
        self.assertEqual(list(self.root.iterdir()), [])
        config.apply_server(self.root, True)
        files = {str(p.relative_to(self.root)): p for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(set(files), {
            "etc/systemd/logind.conf.d/90-omarchy-rice-server.conf",
            "etc/systemd/sleep.conf.d/90-omarchy-rice-server.conf",
            "etc/udev/rules.d/90-omarchy-rice-server.rules",
        })
        for rel, path in files.items():
            self.assertEqual(path.read_bytes(), (ROOT / rel).read_bytes())
            self.assertEqual(path.stat().st_mode & 0o777, 0o644)
        before = [p.stat().st_mtime_ns for p in files.values()]
        config.apply_server(self.root, True)
        self.assertEqual([p.stat().st_mtime_ns for p in files.values()], before)
        self.run_command.assert_not_called()

    def test_conflict_or_symlink_stops_before_first_write(self):
        rule = self.root / config.SERVER_RULE
        rule.parent.mkdir(parents=True)
        rule.write_text("custom rule")
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            config.apply_server(self.root, True)
        self.assertEqual(rule.read_text(), "custom rule")
        rule.unlink()
        rule.symlink_to(ROOT / config.SERVER_RULE)
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            config.apply_server(self.root, True)
        self.assertFalse((self.root / "etc/systemd").exists())

    def test_reload_targets_only_the_hp_button_and_checks_inhibition(self):
        for ident, name, phys in [
            (4, "AT keyboard", "isa0060/serio0"),
            (7, "Wireless hotkeys", "other/input0"),
            (23, "Wireless hotkeys", "HPQ6001/input0"),
        ]:
            device = self.root / f"input{ident}"
            device.mkdir()
            (device / "name").write_text(name)
            (device / "phys").write_text(phys)
        hp = self.root / "input23"
        (hp / "inhibited").write_text("1")
        config.reload_server(self.root)
        self.assertEqual(self.run_command.call_args_list, [
            call(["systemctl", "reload", "systemd-logind.service"], check=True),
            call(["udevadm", "control", "--reload"], check=True),
            call(["udevadm", "trigger", "--settle", "--action=change", hp], check=True),
        ])
        (hp / "inhibited").write_text("0")
        with self.assertRaisesRegex(ValueError, "still enabled"):
            config.reload_server(self.root)
