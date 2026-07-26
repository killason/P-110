from PyQt5.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QPushButton
)

from gui.widgets.status_tile import StatusTile


class ModuleWidget(QWidget):

    def __init__(self, name: str):
        super().__init__()

        layout = QHBoxLayout(self)

        self.status = StatusTile(name)
        self.status.set_state("gray")

        self.read_button = QPushButton("Читать")

        layout.addWidget(self.status)
        layout.addWidget(self.read_button)

    def set_online(self):

        self.status.set_state("green")

    def set_offline(self):

        self.status.set_state("white")