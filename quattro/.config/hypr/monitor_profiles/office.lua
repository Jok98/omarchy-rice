-- Port of .config/hypr/monitors_ow.conf; declaration order is intentional.
hl.env("GDK_SCALE", "1")
hl.monitor({ output = "", mode = "preferred", position = "auto", scale = 1 })
local MONITOR_PRIMARY = "desc:LG Electronics LG ULTRAGEAR+ 408NTPCCZ200"
local MONITOR_SECONDARY = "desc:Philips Consumer Electronics Company PHL 230B8Q 0x00000035"
local MONITOR_TERTIARY_SOURCE = "desc:LG Display 0x0709"
local MONITOR_TERTIARY = "desc:Invalid Vendor Codename - RTK WIMAXIT 0x01010101"
local PRIMARY_POS = "0x0"
local SECONDARY_POS = "3440x0"
local TERTIARY_POS = "0x1440"
hl.monitor({ output = MONITOR_PRIMARY, mode = "3440x1440@240.09", position = PRIMARY_POS, scale = 1 })
hl.monitor({ output = MONITOR_SECONDARY, mode = "preferred", position = "auto", scale = 1, transform = 1 })
hl.monitor({ output = MONITOR_TERTIARY_SOURCE, mode = "preferred", position = TERTIARY_POS, scale = 1 })
hl.monitor({ output = MONITOR_TERTIARY, mode = "preferred", position = TERTIARY_POS, scale = 1, mirror = MONITOR_TERTIARY_SOURCE })
hl.workspace_rule({ workspace = "1", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "2", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "3", monitor = MONITOR_PRIMARY, persistent = true, default = true })
hl.workspace_rule({ workspace = "4", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "5", monitor = MONITOR_PRIMARY, persistent = true })
hl.workspace_rule({ workspace = "6", monitor = MONITOR_SECONDARY, persistent = true })
hl.workspace_rule({ workspace = "7", monitor = MONITOR_SECONDARY, persistent = true })
hl.workspace_rule({ workspace = "8", monitor = MONITOR_SECONDARY, persistent = true })
hl.workspace_rule({ workspace = "9", monitor = MONITOR_TERTIARY_SOURCE, persistent = true })
hl.workspace_rule({ workspace = "10", monitor = MONITOR_TERTIARY_SOURCE, persistent = true })
hl.workspace_rule({ workspace = "11", monitor = MONITOR_TERTIARY_SOURCE, persistent = true })
