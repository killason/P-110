#Универсальная карточка двигателя.

from PyQt5.QtWidgets import (
    QGroupBox,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton
)

from gui.widgets.status_tile import StatusTile


class DeviceCard(QGroupBox):

    def __init__(
            self,
            title: str,
            current_labels: list,
            thermal_labels: list
    ):
        super().__init__(title)

        self.setMinimumWidth(260)

        layout = QVBoxLayout(self)

        self.run_state = StatusTile(
            "Отключен"
        )

        layout.addWidget(
            self.run_state
        )

        self.thermal_tiles = []

        for text in thermal_labels:

            tile = StatusTile(
                f"{text} в норме"
            )

            self.thermal_tiles.append(
                tile
            )

            layout.addWidget(tile)

        self.current_labels = []

        for text in current_labels:

            label = QLabel(
                f"{text}: 0.0 А"
            )

            label.setStyleSheet(
                """
                font-size: 10pt;
                font-weight: 600;
                """
            )

            self.current_labels.append(
                label
            )

            layout.addWidget(label)

        buttons_layout = QHBoxLayout()

        self.start_button = QPushButton(
            "ПУСК"
        )

        self.stop_button = QPushButton(
            "СТОП"
        )

        buttons_layout.addWidget(
            self.start_button
        )

        buttons_layout.addWidget(
            self.stop_button
        )

        layout.addLayout(
            buttons_layout
        )

        