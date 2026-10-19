import QtQuick
import Quickshell
import Quickshell.Hyprland
import qs.Ui
import "WorkspaceModel.js" as Model

BarWidget {
  id: root
  moduleName: "rice-workspaces"

  // Match Waybar's all-outputs=false without assuming a fixed monitor count.
  readonly property var barWindow: root.QsWindow.window
  readonly property string monitorName: barWindow && barWindow.screen ? barWindow.screen.name : ""
  readonly property var workspaces: Model.forMonitor(Hyprland.workspaces.values, monitorName)

  implicitWidth: row.implicitWidth
  implicitHeight: barSize

  Row {
    id: row
    anchors.centerIn: parent
    spacing: 4

    Repeater {
      model: root.workspaces

      WidgetButton {
        required property var modelData
        bar: root.bar
        text: Model.symbol(modelData)
        opacity: modelData.active || modelData.toplevels.values.length > 0 ? 1 : 0.5
        horizontalMargin: 6
        fixedWidth: 24
        fixedHeight: root.barSize
        onPressed: function() {
          if (root.bar)
            root.bar.run("hyprctl dispatch 'hl.dsp.focus({ workspace = \"" + modelData.id + "\" })'")
        }
      }
    }
  }

  WheelHandler {
    onWheel: function(event) {
      if (root.bar)
        root.bar.run("hyprctl dispatch 'hl.dsp.focus({ workspace = \"" + (event.angleDelta.y > 0 ? "e+1" : "e-1") + "\" })'")
      event.accepted = true
    }
  }
}
