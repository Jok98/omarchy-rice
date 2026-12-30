#!/usr/bin/env python3
"""Plan or apply one Omarchy generation, with backups and guarded restore."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from datetime import datetime, timezone


REPO = Path(__file__).resolve().parent.parent
SHARED = (
    "gtk-3.0/bookmarks",
    "gtk-3.0/settings.ini",
    "gtk-4.0/settings.ini",
    "nvim/lua/config/keymaps.lua",
    "omarchy/branding/about.txt",
    "omarchy/branding/screensaver.txt",
)
CONFIG_GROUPS = {
    "hyprland": (".config/hypr",),
    "shell": (
        ".config/omarchy/shell.json",
        ".config/omarchy/shell.toml",
        ".config/omarchy/bar",
        ".config/omarchy/plugins",
        ".config/waybar",
    ),
    "terminal": (
        ".config/ghostty",
        ".config/alacritty",
        ".config/foot",
        ".config/kitty",
        ".config/xdg-terminals.list",
    ),
}


def lexists(path):
    return path.exists() or path.is_symlink()


def fingerprint(path):
    if path.is_symlink():
        return {"kind": "symlink", "target": os.readlink(path)}
    if path.is_file():
        return {
            "kind": "file",
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "mode": stat.S_IMODE(path.stat().st_mode),
        }
    if lexists(path):
        raise ValueError(f"Expected a file, found another object: {path}")
    return None


def safe_path(base, relative):
    rel = Path(relative)
    if rel.is_absolute() or not rel.parts or ".." in rel.parts:
        raise ValueError(f"Unsafe relative path: {relative}")
    current = base
    for part in rel.parts[:-1]:
        current /= part
        if current.is_symlink():
            raise ValueError(f"Refusing a symlinked destination directory: {current}")
        if current.exists() and not current.is_dir():
            raise ValueError(f"Not a destination directory: {current}")
    return base / rel


def generation(home):
    # A staging home is self-contained: never infer its version from this host.
    candidates = [home / ".local/share/omarchy/version"]
    if home == Path.home().resolve():
        candidates.insert(0, Path("/usr/share/omarchy/version"))
    for path in candidates:
        if path.is_file():
            match = re.match(r"(?:v)?(\d+)\.", path.read_text().strip())
            if match:
                major = int(match[1])
                if major not in (3, 4):
                    raise ValueError(f"Unsupported Omarchy major version: {major}")
                return "quattro" if major == 4 else "legacy"
    return None


def sources(target):
    base = REPO / ".config"
    if target == "legacy":
        return {".config/" + str(p.relative_to(base)): p for p in sorted(base.rglob("*")) if p.is_file()}
    result = {".config/" + rel: base / rel for rel in SHARED}
    overlay = REPO / "quattro/.config"
    result.update({".config/" + str(p.relative_to(overlay)): p for p in sorted(overlay.rglob("*")) if p.is_file()})
    return result


def selected_sources(target, groups):
    files = sources(target)
    if not groups:
        return files
    roots = tuple(root for group in set(groups) for root in CONFIG_GROUPS[group])
    return {
        rel: source for rel, source in files.items()
        if any(rel == root or rel.startswith(root + "/") for root in roots)
    }


def replace_file(source, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".omarchy-rice-", dir=dest.parent)
    os.close(fd)
    temp = Path(temporary)
    try:
        shutil.copy2(source, temp)
        os.replace(temp, dest)
    finally:
        temp.unlink(missing_ok=True)


def restore(home, backup, apply):
    # The manifest belongs to this tool, but validate it before using any paths.
    manifest = json.loads((backup / "manifest.json").read_text())
    if manifest.get("version") != 1 or manifest.get("home") != str(home):
        raise ValueError("Backup format or destination home does not match")
    entries = manifest["files"]
    seen = set()
    pending = []
    for entry in entries:
        rel = entry["path"]
        if rel in seen:
            raise ValueError(f"Duplicate backup path: {rel}")
        seen.add(rel)
        dest = safe_path(home, rel)
        current = fingerprint(dest)
        if current == entry["previous"]:
            continue  # Never copied, or already restored after a partial apply.
        if current != entry["applied"]:
            raise ValueError(f"File changed since apply; restore would discard edits: {dest}")
        previous = entry["previous"]
        if previous is not None:
            saved = safe_path(backup / "files", rel)
            if fingerprint(saved) != previous:
                raise ValueError(f"Backup failed integrity check: {saved}")
        pending.append(entry)
    for entry in pending:
        dest = home / entry["path"]
        print(f"RESTORE {dest}")
        if not apply:
            continue
        previous = entry["previous"]
        if previous is None:
            dest.unlink()
        elif previous["kind"] == "symlink":
            dest.unlink()
            dest.symlink_to(previous["target"])
        else:
            replace_file(backup / "files" / entry["path"], dest)
    print(f"{'Restored' if apply else 'Would restore'} {len(pending)} files")


SERVER_RULE = "etc/udev/rules.d/90-omarchy-rice-server.rules"
SERVER_FILES = (
    "etc/systemd/sleep.conf.d/90-omarchy-rice-server.conf",
    "etc/systemd/logind.conf.d/90-omarchy-rice-server.conf",
    SERVER_RULE,
)


def reload_server(inputs):
    subprocess.run(["systemctl", "reload", "systemd-logind.service"], check=True)
    subprocess.run(["udevadm", "control", "--reload"], check=True)
    for device in inputs.glob("input[0-9]*"):
        try:
            if (device / "name").read_text().strip() != "Wireless hotkeys":
                continue
            if (device / "phys").read_text().strip() != "HPQ6001/input0":
                continue
        except FileNotFoundError:
            continue  # An unrelated input device may disappear during discovery.
        subprocess.run(["udevadm", "trigger", "--settle", "--action=change", device], check=True)
        if (device / "inhibited").read_text().strip() != "1":
            raise ValueError(f"Airplane mode key still enabled: {device}")


def apply_server(root, apply):
    """Keep /etc separate from home backups. Never replace local overrides."""
    pending = []
    for rel in SERVER_FILES:
        source = safe_path(REPO, rel)
        dest = safe_path(root, rel)
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"Expected a regular source file: {source}")
        data = source.read_bytes()
        if lexists(dest):
            if dest.is_symlink() or not dest.is_file() or dest.read_bytes() != data:
                raise ValueError(f"Conflicting server configuration: {dest}")
            print(f"OK {dest}")
        else:
            print(f"INSTALL {dest}")
            pending.append((dest, data))

    if not apply:
        print(f"Would install {len(pending)} files")
        return 0
    live = root == Path("/")
    if live:
        if os.geteuid() != 0:
            raise ValueError("Run sudo ./script/apply_conf.sh --only server --apply")
        subprocess.run(["udevadm", "verify", REPO / SERVER_RULE], check=True)
    for dest, data in pending:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as output:
            output.write(data)
            os.fchmod(output.fileno(), 0o644)
    print(f"Installed {len(pending)} files")

    # Also reload on a retry after an interrupted installation.
    if live:
        reload_server(Path("/sys/class/input"))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("auto", "legacy", "quattro"), default="auto")
    parser.add_argument("--home", type=Path)
    parser.add_argument("--backup-dir", type=Path)
    parser.add_argument("--restore", type=Path, help="Restore a backup created by this script")
    parser.add_argument(
        "--only", choices=(*CONFIG_GROUPS, "server"), action="append",
        help="Combine desktop groups or use server alone for the system overrides in /etc",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Write files; default is a dry run")
    mode.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    if args.only and "server" in args.only:
        if args.only != ["server"] or args.home or args.backup_dir or args.restore:
            parser.error("--only server is separate from desktop groups, home and backup options")
        return apply_server(Path("/"), args.apply)
    home = (args.home or Path.home()).expanduser().resolve()
    if args.restore:
        if args.only:
            raise ValueError("--only cannot be combined with --restore; restore the selected backup as a whole")
        restore(home, args.restore.expanduser().resolve(), args.apply)
        return 0
    detected = generation(home)
    target = detected if args.target == "auto" else args.target
    if target is None:
        raise ValueError("Cannot detect Omarchy; choose --target legacy or --target quattro")
    if args.apply and detected and target != detected:
        raise ValueError(f"Refusing {target} files on an installed {detected} system")
    if args.apply and detected is None and home == Path.home().resolve():
        raise ValueError("Cannot identify the active Omarchy generation; refusing to write the home")

    changed = []
    for rel, source in sorted(selected_sources(target, args.only).items()):
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"Expected a regular source file: {source}")
        dest = safe_path(home, rel)
        previous = fingerprint(dest)
        applied = fingerprint(source)
        if previous == applied:
            continue
        changed.append((rel, source, previous, applied))
    print(f"Target: {target}; detected: {detected or 'staging destination'}")
    if args.only:
        print("Groups: " + ", ".join(sorted(set(args.only))))
    for rel, _, _, _ in changed:
        print(f"COPY {home / rel}")
    if not args.apply or not changed:
        print(f"{'Would copy' if not args.apply else 'Changed'} {len(changed)} files")
        return 0

    # Validate and back up all previous files before writing any destination file.
    parent = args.backup_dir.expanduser().resolve() if args.backup_dir else home / ".local/state/omarchy-rice/backups"
    if args.backup_dir is None:
        safe_path(home, ".local/state/omarchy-rice/backups/check")
    parent.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-")
    backup = Path(tempfile.mkdtemp(prefix=stamp, dir=parent))
    manifest = {"version": 1, "home": str(home), "target": target, "files": []}
    if args.only:
        manifest["groups"] = sorted(set(args.only))
    for rel, _, previous, applied in changed:
        if previous is not None:
            saved = backup / "files" / rel
            saved.parent.mkdir(parents=True, exist_ok=True)
            if previous["kind"] == "symlink":
                saved.symlink_to(previous["target"])
            else:
                shutil.copy2(home / rel, saved)
        manifest["files"].append({"path": rel, "previous": previous, "applied": applied})
    (backup / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Backup: {backup}", flush=True)
    try:
        for rel, source, _, _ in changed:
            replace_file(source, home / rel)
    except OSError:
        print(f"Apply stopped; backup and file list are available at {backup}", file=sys.stderr)
        raise
    print(f"Copied {len(changed)} files")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
