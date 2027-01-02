import QtQuick 2.15
Rectangle {
    id: root
    color: "#060a14"
    property int stage
    Image {
        anchors.fill: parent
        source: "images/background.jpg"
        fillMode: Image.PreserveAspectCrop
        asynchronous: true
    }
    Image {
        id: logo
        anchors.centerIn: parent
        width: Math.min(root.width, root.height) * 0.32
        height: width
        source: "images/logo.png"
        fillMode: Image.PreserveAspectFit
        smooth: true
        SequentialAnimation on opacity {
            loops: Animation.Infinite
            NumberAnimation { from: 1; to: 0.65; duration: 900; easing.type: Easing.InOutSine }
            NumberAnimation { from: 0.65; to: 1; duration: 900; easing.type: Easing.InOutSine }
        }
    }
}
