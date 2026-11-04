-- Current three-screen desk: LG above WIMAXIT, laptop on their right.
-- Match models so swapping HDMI/USB-C cables does not swap workspace ownership.
-- The USB-C/HDMI converter repeats LG EDID extensions. Use the native 60 Hz
-- timing read from the intact EDID over HDMI, verified on the USB-C connection.
hl.env("GDK_SCALE", "1")

local LG = "desc:LG Electronics LG ULTRAGEAR+"
local WIM = "desc:Invalid Vendor Codename - RTK WIMAXIT"
local LAPTOP = "eDP-1"

-- XR30 on LG and laptop avoids the Intel CCS/DDB allocation failure.
-- WIM already uses an uncompressed buffer on this three-screen setup.
hl.monitor({ output = LG, mode = "modeline 320.01 3440 3448 3480 3600 1440 1453 1461 1481 +hsync -vsync", position = "0x0", scale = 1, bitdepth = 10 })
-- Align right edges so both external screens share a boundary with the laptop.
hl.monitor({ output = WIM, mode = "1920x1080@60", position = "1520x1440", scale = 1 })
hl.monitor({ output = LAPTOP, mode = "1920x1080@59.98", position = "3440x720", scale = 1, bitdepth = 10 })

for workspace = 1, 10 do
  local monitor = workspace <= 5 and LG or (workspace <= 8 and WIM or LAPTOP)
  hl.workspace_rule({
    workspace = tostring(workspace),
    monitor = monitor,
    persistent = true,
    default = workspace == 3 or workspace == 6 or workspace == 9,
  })
end
