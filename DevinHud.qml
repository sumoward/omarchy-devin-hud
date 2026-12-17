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

    Rectangle {
        anchors.fill: parent
        color: "#fff1e5"
        border.color: "#ccc1b7"
        border.width: 1
        radius: 2
    }

    Text {
        id: label
        anchors.centerIn: parent
        text: root.displayText
        color: root.severity === "critical" ? "#990f3d"
             : root.severity === "warning"  ? "#b35c00"
             : root.severity === "normal"   ? "#0d7680"
             : "#66605c"
        font.pixelSize: 12
        font.family: "Georgia"
    }
}
