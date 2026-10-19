-- Keep the profile selected in the legacy working tree.
-- Available: default, narch, narch_2m, two_monitors, office.
-- Change this value to select another machine/setup.
local profile = "narch_2m"
require("hypr.monitor_profiles." .. profile)
