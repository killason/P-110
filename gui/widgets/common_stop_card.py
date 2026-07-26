from PyQt5.QtWidgets import (
    QGroupBox,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton
)

from gui.widgets.status_tile import StatusTile


class CommonStopCard(QGroupBox):

    def __init__(self):
        super().__init__("Общий стоп")

        layout = QVBoxLayout(self)

        self.state_tile = StatusTile(
            "Работа"
        )

        layout.addWidget(
            self.state_tile
        )

        buttons_layout = QHBoxLayout()

        self.work_button = QPushButton(
            "РАБОТА"
        )

        self.stop_button = QPushButton(
            "СТОП"
        )

        buttons_layout.addWidget(
            self.work_button
        )

        buttons_layout.addWidget(
            self.stop_button
        )

        layout.addLayout(
            buttons_layout
        )