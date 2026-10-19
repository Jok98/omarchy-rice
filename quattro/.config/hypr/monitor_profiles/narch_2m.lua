-- Port of .config/hypr/monitors_narch_2m.conf; declaration order is intentional.
hl.env("GDK_SCALE", "1")
local MONITOR_PRIMARY = "desc:Microstep MSI AG321CQR DB4H081402289"
local MONITOR_SECONDARY = "eDP-1"
local PRIMARY_POS = "1920x0"
local SECONDARY_POS = "0x0"
hl.monitor({ output = MONITOR_PRIMARY, mode = "2560x1440@59.95", position = PRIMARY_POS, scale = 1 })
hl.monitor({ output = MONITOR_SECONDARY, mode = "1920x1080@59.98", position = SECONDARY_POS, scale = 1 })
hl.workspace_rule({ workspace = "1", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "2", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "3", monitor = MONITOR_PRIMARY, persistent = true, default = true })
hl.workspace_rule({ workspace = "4", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "5", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "6", monitor = MONITOR_SECONDARY, persistent = true })
hl.workspace_rule({ workspace = "7", monitor = MONITOR_SECONDARY, persistent = true })
hl.workspace_rule({ workspace = "8", monitor = MONITOR_SECONDARY, persistent = true })
