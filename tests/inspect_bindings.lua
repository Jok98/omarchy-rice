-- Record the port using the pinned Omarchy helper implementation, without IPC.
local effective = {}
local function canonical(keys)
  local parts = {}
  for part in keys:gmatch("[^+]+") do
    table.insert(parts, (part:gsub("^%s+", ""):gsub("%s+$", "")):upper())
  end
  local key = table.remove(parts)
  table.sort(parts)
  table.insert(parts, key)
  return table.concat(parts, "+")
end
local function action(kind, arg) return { kind = kind, arg = arg or "" } end
hl = {
  unbind = function(keys) effective[canonical(keys)] = nil end,
  bind = function(keys, dispatcher, options)
    effective[canonical(keys)] = { dispatcher = dispatcher, description = options.description or "", mouse = options.mouse == true }
  end,
  dsp = {
    exec_cmd = function(command) return action("exec", command) end,
    focus = function(options)
      return options.workspace and action("workspace", options.workspace) or action("movefocus", options.direction)
    end,
    layout = function(message) return action("layoutmsg", message) end,
    window = {
      close = function() return action("killactive") end,
      fullscreen = function(options)
        assert(options.mode == "fullscreen" or options.mode == "maximized")
        return action("fullscreen", options.mode == "fullscreen" and "0" or "1")
      end,
      move = function(options) return action("movetoworkspace", options.workspace) end,
      pseudo = function() return action("pseudo") end,
      float = function(options) assert(options.action == "toggle"); return action("togglefloating") end,
      swap = function(options) return action("swapwindow", options.direction) end,
      drag = function() return action("movewindow") end,
      resize = function() return action("resizewindow") end,
    },
  },
}
dofile(arg[1])
dofile(arg[2])
local function quote(value)
  local text = value:gsub("\\", "\\\\"):gsub('"', '\\"'):gsub("\n", "\\n"):gsub("\r", "\\r"):gsub("\t", "\\t")
  return '"' .. text .. '"'
end
local rows = {}
for key, record in pairs(effective) do
  table.insert(rows, quote(key) .. ':{"kind":' .. quote(record.dispatcher.kind) .. ',"arg":' .. quote(record.dispatcher.arg) .. ',"description":' .. quote(record.description) .. ',"mouse":' .. tostring(record.mouse) .. '}')
end
table.sort(rows)
print("{" .. table.concat(rows, ",") .. "}")
