-- Port of .config/hypr/monitors_narch.conf; declaration order is intentional.
hl.env("GDK_SCALE", "1")
local MONITOR_PRIMARY = "eDP-1"
local PRIMARY_POS = "0x0"
hl.monitor({ output = MONITOR_PRIMARY, mode = "1920x1080@59.98", position = PRIMARY_POS, scale = 1 })
hl.workspace_rule({ workspace = "1", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "2", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "3", monitor = MONITOR_PRIMARY, persistent = true, default = true })
hl.workspace_rule({ workspace = "4", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "5", monitor = MONITOR_PRIMARY, persistent = true })
