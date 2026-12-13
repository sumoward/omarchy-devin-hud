import QtQuick
import QtQuick.Layouts
import Quickshell.Io

Item {
    id: root
    implicitWidth: label.implicitWidth + 16
    implicitHeight: 24

    property string displayText: "Devin idle"
    property string severity: "idle"

    Process {
        id: poller
        command: ["omarchy-devin-hud", "--format", "waybar"]
        running: true
        stdout: SplitParser {
            onRead: data => {
                try {
                    const parsed = JSON.parse(data)
                    root.displayText = parsed.text || "Devin idle"
                    root.severity = parsed.class || "idle"
                } catch (e) {}
            }
        }
    }

    Timer {
        interval: 3000
        running: true
        repeat: true
        onTriggered: poller.running = true
    }

    Text {
        id: label
        anchors.centerIn: parent
        text: root.displayText
        color: root.severity === "critical" ? "#f38ba8"
             : root.severity === "warning"  ? "#fab387"
             : root.severity === "normal"   ? "#a6e3a1"
             : "#7f849c"
        font.pixelSize: 12
        font.family: "monospace"
    }
}
