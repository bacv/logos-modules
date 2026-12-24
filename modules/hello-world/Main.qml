import QtQuick
import QtQuick.Layouts

import Logos.Theme
import Logos.Controls

Rectangle {
    id: root

    property string greeted: ""

    color: Theme.palette.background

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: Theme.spacing.xlarge
        spacing: Theme.spacing.large

        LogosText {
            Layout.fillWidth: true
            text: root.greeted ? qsTr("Hello, %1!").arg(root.greeted) : qsTr("Hello, world!")
            textFormat: Text.PlainText
            wrapMode: Text.Wrap
            font.pixelSize: 32
        }

        RowLayout {
            Layout.fillWidth: true
            Layout.maximumWidth: 480
            spacing: Theme.spacing.medium

            LogosTextField {
                id: nameField
                Layout.fillWidth: true
                placeholderText: qsTr("Your name")
            }

            LogosButton {
                text: qsTr("Say hello")
                onClicked: root.greeted = nameField.text.trim()
            }
        }

        Item { Layout.fillHeight: true }
    }
}
