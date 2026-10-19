#!/usr/bin/env bash

# Keep full upgrades on Omarchy's supported path. A skipped upgrade must not
# refresh only the database and leave a later install with a partial upgrade.
rice_update_system() {
  if [[ ${SKIP_UPGRADE:-0} == 1 ]]; then
    printf '%s\n' 'Skipping system upgrade and database refresh.'
    return 0
  fi
  if command -v omarchy >/dev/null 2>&1; then
    omarchy update -y
  else
    sudo pacman -Syu --noconfirm
  fi
}
