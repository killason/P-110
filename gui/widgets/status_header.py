from PyQt5.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QPushButton,
    QComboBox
)

from gui.widgets.status_tile import StatusTile


class StatusHeader(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        self.connection_button = QPushButton(
            "OFFLINE"
        )

        self.connection_button.setStyleSheet(
            """
            QPushButton {
                background-color: lightgray;
                font-weight: bold;
            }
            """
        )

        # self.header.connection_button.setStyleSheet(
        #     """
        #     QPushButton {
        #         background-color: lightgreen;
        #         font-weight: bold;
        #     }
        #     """
        # )

        self.connection_button.setMinimumHeight(
            36
        )

        self.com_port = QComboBox()

        self.baudrate = QComboBox()

        self.baudrate.addItems([
            "38400",
            "19200",
            "9600"
        ])

        self.mode_tile = StatusTile(
            "Выбрано 1 двиг."
        )

        self.insulation_tile = StatusTile(
            "Rиз в норме"
        )

        self.power_tile = StatusTile(
            "И.О. 55 кВт"
        )

        self.test_tile = StatusTile(
            "Работа"
        )

        layout.addWidget(
            self.connection_button,
            1
        )

        layout.addWidget(
            self.com_port,
            1
        )

        layout.addWidget(
            self.baudrate,
            1
        )

        layout.addWidget(
            self.mode_tile,
            2
        )

        layout.addWidget(
            self.insulation_tile,
            2
        )

        layout.addWidget(
            self.power_tile,
            2
        )

        layout.addWidget(
            self.test_tile,
            2
        )