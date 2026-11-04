#!/usr/bin/env python3
"""Verify the prepared configuration against a pinned Omarchy Git release."""

import argparse
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import tomllib


ROOT = Path(__file__).resolve().parents[1]


def run(command, **kwargs):
    result = subprocess.run(command, capture_output=True, text=True, timeout=30, **kwargs)
    if result.returncode:
        raise RuntimeError(f"Command failed ({result.returncode}): {' '.join(map(str, command))}\n{result.stdout}\n{result.stderr}")
    return result.stdout


def canonical(modifiers, key):
    return "+".join([*sorted(modifiers.upper().split()), key.upper()])


def legacy_bindings():
    # Omarchy 3.8.5 inherited this from default/hypr/bindings/utilities.conf.
    # Quattro changes its meaning, so it needs an explicit preserving override.
    effective = {
        canonical("SUPER ALT", "SPACE"): {
            "kind": "exec", "arg": "omarchy-menu toggle root",
            "description": "Omarchy menu", "mouse": False,
        }
    }
    for line in (ROOT / ".config/hypr/bindings.conf").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        kind, body = map(str.strip, line.split("=", 1))
        parts = [part.strip() for part in body.split(",")]
        if kind == "unbindd" or parts[1] == "ALT":
            continue  # Inert directives documented in docs/quattro-migration.md.
        key = canonical(*parts[:2])
        if kind == "unbind":
            effective.pop(key, None)
            continue
        if kind == "bind":
            description, dispatcher, argument = "", parts[2], ",".join(parts[3:]).strip()
        else:
            description, dispatcher, argument = parts[2], parts[3], ",".join(parts[4:]).strip()
        argument = {"omarchy-launch-walker": "omarchy-menu toggle apps", "omarchy-toggle-waybar": "omarchy-toggle-bar"}.get(argument, argument)
        effective[key] = {"kind": dispatcher, "arg": argument, "description": description, "mouse": kind == "bindmd"}
    return effective


def legacy_monitors(filename):
    variables = {}
    rows = []

    def value(text):
        return variables[text[1:]] if text.startswith("$") else text

    for line in (ROOT / ".config/hypr" / filename).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        kind, body = map(str.strip, line.split("=", 1))
        if kind.startswith("$"):
            variables[kind[1:]] = body
            continue
        parts = [part.strip() for part in body.split(",")]
        if kind == "env":
            rows.append(["env", *parts])
        elif kind == "monitor":
            extras = dict(zip(parts[4::2], parts[5::2]))
            rows.append(["monitor", *[value(part) for part in parts[:4]], extras.get("transform", ""), value(extras.get("mirror", ""))])
        elif kind == "workspace":
            options = dict(part.split(":", 1) for part in parts[1:])
            rows.append(["workspace", parts[0], value(options["monitor"]), options.get("persistent", "false"), options.get("default", "false")])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path, default=Path.home() / ".local/share/omarchy")
    parser.add_argument("--ref", default="v4.0.5")
    args = parser.parse_args()
    for executable in ("git", "lua", "luac", "Hyprland", "node"):
        if not shutil.which(executable):
            raise RuntimeError(f"Required verification tool is unavailable: {executable}")
    # Arch may expose Qt 5 as qmlformat on PATH; the shell uses Qt 6 syntax.
    qmlformat = next((candidate for candidate in (
        shutil.which("qmlformat6"), "/usr/lib/qt6/bin/qmlformat", shutil.which("qmlformat"),
    ) if candidate and os.access(candidate, os.X_OK)), None)
    if not qmlformat:
        raise RuntimeError("Required verification tool is unavailable: qmlformat (Qt 6)")
    for path in sorted((ROOT / "quattro/.config").rglob("*.lua")):
        run(["luac", "-p", str(path)])
    for path in sorted((ROOT / "script").rglob("*.sh")):
        run(["bash", "-n", str(path)])
    for path in sorted((ROOT / "quattro/.config").rglob("*.json*")):
        json.loads(path.read_text())
    with (ROOT / "quattro/.config/omarchy/shell.toml").open("rb") as file:
        tomllib.load(file)
    for path in sorted((ROOT / "quattro/.config").rglob("*.qml")):
        run([qmlformat, str(path)])
    print("Lua, shell, JSON, TOML and QML syntax: passed", flush=True)
    print(run(["node", str(ROOT / "tests/test_workspace_model.js")]).strip(), flush=True)
    with tempfile.TemporaryDirectory(prefix="rice-quattro-verify-") as directory:
        temporary = Path(directory)
        upstream = temporary / "upstream"
        upstream.mkdir()
        archive = subprocess.check_output(["git", "-C", str(args.upstream), "archive", args.ref, "default/hypr"])
        with tarfile.open(fileobj=io.BytesIO(archive)) as tree:
            for member in tree:
                if not member.isfile():
                    continue
                path = upstream / member.name
                if not path.resolve().is_relative_to(upstream):
                    raise RuntimeError("Unsafe path in upstream archive")
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(tree.extractfile(member).read())
        home = temporary / "home"
        home.mkdir()
        run([sys.executable, str(ROOT / "script/apply_conf.py"), "--target", "quattro", "--home", str(home), "--apply"])
        raw = run(["lua", str(ROOT / "tests/inspect_bindings.lua"), str(upstream / "default/hypr/helpers.lua"), str(home / ".config/hypr/bindings.lua")])
        actual = json.loads(raw)
        expected = legacy_bindings()
        if actual != expected:
            differences = {key: {"expected": expected.get(key), "actual": actual.get(key)} for key in expected.keys() | actual.keys() if expected.get(key) != actual.get(key)}
            raise RuntimeError("Binding regression: " + json.dumps(differences, indent=2))
        print(f"Effective personal binding parity: {len(actual)} combinations passed", flush=True)

        runtime = temporary / "runtime"
        runtime.mkdir(mode=0o700)
        env = {**os.environ, "HOME": str(home), "OMARCHY_PATH": str(upstream), "PATH": "/usr/bin:/bin", "XDG_CONFIG_HOME": str(home / ".config"), "XDG_DATA_HOME": str(home / ".local/share"), "XDG_STATE_HOME": str(home / ".local/state"), "XDG_CACHE_HOME": str(home / ".cache"), "XDG_RUNTIME_DIR": str(runtime)}
        for key in ("HYPRLAND_INSTANCE_SIGNATURE", "WAYLAND_DISPLAY", "DISPLAY", "DBUS_SESSION_BUS_ADDRESS"):
            env.pop(key, None)
        profiles = {"default": "monitors.conf", "narch": "monitors_narch.conf", "narch_2m": "monitors_narch_2m.conf", "two_monitors": "monitors_2m.conf", "office": "monitors_ow.conf"}
        profile_directory = home / ".config/hypr/monitor_profiles"
        for profile in sorted(set(profiles) | {path.stem for path in profile_directory.glob("*.lua")}):
            profile_path = profile_directory / f"{profile}.lua"
            if profile in profiles:
                captured = run(["lua", str(ROOT / "tests/inspect_monitors.lua"), str(profile_path)])
                if [row.split("\t") for row in captured.splitlines()] != legacy_monitors(profiles[profile]):
                    raise RuntimeError(f"Monitor rule regression in {profile}")
            (home / ".config/hypr/monitors.lua").write_text(f'require("hypr.monitor_profiles.{profile}")\n')
            output = run(["Hyprland", "--verify-config", "--config", str(home / ".config/hypr/hyprland.lua")], env=env)
            if "config ok" not in output.lower():
                raise RuntimeError(f"Hyprland did not confirm profile {profile}:\n{output}")
            checks = "Monitor rule parity and Hyprland parser" if profile in profiles else "Hyprland parser"
            print(f"{checks}, profile {profile}: passed", flush=True)
    run(["git", "--no-optional-locks", "-C", str(ROOT), "diff", "--check"])
    print("Quattro preparation checks passed; live runtime remains unqualified.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"Verification failed: {error}", file=sys.stderr)
        sys.exit(1)
