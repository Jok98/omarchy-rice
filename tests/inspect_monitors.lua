-- Capture monitor rules without connecting to a running compositor.
local function emit(parts)
  for index, value in ipairs(parts) do parts[index] = tostring(value) end
  print(table.concat(parts, "\t"))
end
hl = {
  env = function(key, value) emit({ "env", key, value }) end,
  monitor = function(rule)
    emit({ "monitor", rule.output, rule.mode, rule.position, rule.scale, rule.transform or "", rule.mirror or "" })
  end,
  workspace_rule = function(rule)
    emit({ "workspace", rule.workspace, rule.monitor, rule.persistent == true, rule.default == true })
  end,
}
dofile(arg[1])
