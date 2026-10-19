import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class SystemUpdateTests(unittest.TestCase):
    def run_helper(self, omarchy=True, skip=False, fail=False):
        with tempfile.TemporaryDirectory(prefix="rice-upgrade-test-") as tmp:
            directory = Path(tmp)
            log = directory / "calls"
            for name in (["sudo", "omarchy"] if omarchy else ["sudo"]):
                program = directory / name
                program.write_text('#!/bin/bash\nprintf "%s\\n" "' + name + ' $*" >> "$CALL_LOG"\nexit ' + ("7" if fail else "0") + '\n')
                program.chmod(0o755)
            env = {**os.environ, "PATH": str(directory), "CALL_LOG": str(log), "SKIP_UPGRADE": "1" if skip else "0"}
            command = 'source "$1"; rice_update_system'
            result = subprocess.run(["/bin/bash", "-c", command, "rice-test", str(ROOT / "script/lib/system_update.sh")], env=env, capture_output=True, text=True)
            return result.returncode, log.read_text().splitlines() if log.exists() else []

    def test_omarchy_upgrade_uses_its_supported_entrypoint(self):
        self.assertEqual(self.run_helper(), (0, ["omarchy update -y"]))

    def test_plain_arch_uses_a_complete_upgrade(self):
        self.assertEqual(self.run_helper(omarchy=False), (0, ["sudo pacman -Syu --noconfirm"]))

    def test_skip_does_not_refresh_databases(self):
        self.assertEqual(self.run_helper(skip=True), (0, []))

    def test_upgrade_failure_is_propagated(self):
        self.assertEqual(self.run_helper(fail=True)[0], 7)
