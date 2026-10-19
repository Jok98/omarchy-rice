const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const source = fs.readFileSync(path.join(__dirname, "../quattro/.config/omarchy/bar/modules/WorkspaceModel.js"), "utf8").replace(/^\.pragma library\s*/, "");
const model = {};
vm.runInNewContext(source, model);
const workspaces = [
  { id: 8, monitor: { name: "eDP-1" }, active: true },
  { id: 1, monitor: { name: "DP-1" }, active: true },
  { id: 6, monitor: { name: "eDP-1" } },
  { id: 7, monitor: { name: "eDP-1" } },
  { id: 11, monitor: { name: "HDMI-A-1" } },
  { id: -99, monitor: { name: "eDP-1" } },
];
assert.deepEqual(Array.from(model.forMonitor(workspaces, "eDP-1"), value => value.id), [6, 7, 8]);
assert.deepEqual(Array.from(model.forMonitor(workspaces, "DP-1"), value => value.id), [1]);
assert.deepEqual(Array.from(model.forMonitor(workspaces, "HDMI-A-1"), value => value.id), [11]);
assert.deepEqual(Array.from(model.forMonitor(workspaces, "disconnected")), []);
assert.equal(model.symbol({ active: true }), "●");
assert.equal(model.symbol({ urgent: true }), "!");
assert.equal(model.symbol({}), "━");
console.log("Workspace filtering and symbols: passed");
