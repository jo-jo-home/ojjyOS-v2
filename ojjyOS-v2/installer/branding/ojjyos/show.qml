/* ojjyOS v2 Installation Slideshow */
import QtQuick 2.0

Slideshow {
    id: slideshow

    Slide {
        Image {
            id: slide1
            source: "slide1.png"
            width: parent.width
            height: parent.height
            fillMode: Image.PreserveAspectFit
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: parent.height * 0.3
            text: "Welcome to ojjyOS v2"
            font.pixelSize: 32
            font.bold: true
            color: "#f1f5f9"
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: parent.height * 0.4
            text: "A modern, beautiful Linux desktop"
            font.pixelSize: 18
            color: "#94a3b8"
        }
    }

    Slide {
        Rectangle {
            anchors.fill: parent
            color: "#0f172a"
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: -50
            text: "🎨"
            font.pixelSize: 72
        }

        Text {
            anchors.centerIn: parent
            text: "Stunning Blue Glassmorphism"
            font.pixelSize: 28
            font.bold: true
            color: "#f1f5f9"
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: 50
            text: "Translucent panels, subtle blur effects,\nand smooth animations"
            font.pixelSize: 16
            color: "#94a3b8"
            horizontalAlignment: Text.AlignHCenter
        }
    }

    Slide {
        Rectangle {
            anchors.fill: parent
            color: "#0f172a"
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: -50
            text: "🚀"
            font.pixelSize: 72
        }

        Text {
            anchors.centerIn: parent
            text: "Lightweight & Fast"
            font.pixelSize: 28
            font.bold: true
            color: "#f1f5f9"
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: 50
            text: "Optimized for performance,\neven on older hardware"
            font.pixelSize: 16
            color: "#94a3b8"
            horizontalAlignment: Text.AlignHCenter
        }
    }

    Slide {
        Rectangle {
            anchors.fill: parent
            color: "#0f172a"
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: -50
            text: "📦"
            font.pixelSize: 72
        }

        Text {
            anchors.centerIn: parent
            text: "Ready to Use"
            font.pixelSize: 28
            font.bold: true
            color: "#f1f5f9"
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: 50
            text: "Browser, file manager, text editor,\nand more pre-installed"
            font.pixelSize: 16
            color: "#94a3b8"
            horizontalAlignment: Text.AlignHCenter
        }
    }

    Slide {
        Rectangle {
            anchors.fill: parent
            color: "#0f172a"
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: -50
            text: "❤️"
            font.pixelSize: 72
        }

        Text {
            anchors.centerIn: parent
            text: "Made by Jonas Lee"
            font.pixelSize: 28
            font.bold: true
            color: "#f1f5f9"
        }

        Text {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: 50
            text: "Enjoy your new ojjyOS v2 experience!"
            font.pixelSize: 16
            color: "#94a3b8"
        }
    }

    // Slide timer (milliseconds per slide)
    Timer {
        interval: 5000
        running: true
        repeat: true
        onTriggered: slideshow.currentSlide = (slideshow.currentSlide + 1) % 5
    }
}
