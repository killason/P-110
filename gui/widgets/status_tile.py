from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import Qt


class StatusTile(QLabel):

    def __init__(self, text=""):
        super().__init__(text)

        self.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)

        #self.setStyleSheet("padding-left: 10px;")

        self.setMinimumHeight(36)

        self.set_state("neutral")

    def set_state(self, state: str):

        colors = {
    "neutral": "#ffffff",
    "green": "#8df58d",
    "red": "#ff8b8b",
    "yellow": "#ffe58f",
    "gray": "#d3d3d3"
}

        color = colors.get(
            state,
            colors["neutral"]
        )

        self.setStyleSheet(
            f"""
            QLabel
            {{
                background-color: {color};
                
                border-radius: 0px;

                font-size: 10pt;
                font-weight: 600;

                padding: 0px;
            }}
            """
        )