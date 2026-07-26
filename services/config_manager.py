import json
from pathlib import Path


class ConfigManager:

    def __init__(self):

        self.modules = {}
        self.ui = {}

        self.load()

    def load(self):

        config_dir = Path("config")

        with open(
            config_dir / "modules.json",
            encoding="utf-8"
        ) as f:

            self.modules = json.load(f)

        with open(
            config_dir / "ui.json",
            encoding="utf-8"
        ) as f:

            self.ui = json.load(f)