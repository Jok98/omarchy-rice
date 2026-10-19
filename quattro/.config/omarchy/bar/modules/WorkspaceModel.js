.pragma library

function forMonitor(workspaces, monitorName) {
  return workspaces.filter(function(workspace) {
    return workspace.id > 0 && workspace.monitor && workspace.monitor.name === monitorName
  }).sort(function(left, right) { return left.id - right.id })
}

function symbol(workspace) {
  return workspace.active ? "\u25cf" : (workspace.urgent === true ? "!" : "\u2501")
}
