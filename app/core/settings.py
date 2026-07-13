import json
from pathlib import Path


class Settings:

    FILE = Path("config/settings.json")

    @classmethod
    def load(cls):

        if not cls.FILE.exists():

            return {}

        with open(cls.FILE, "r") as file:

            return json.load(file)

    @classmethod
    def save(cls, data):

        cls.FILE.parent.mkdir(exist_ok=True)

        with open(cls.FILE, "w") as file:

            json.dump(data, file, indent=4) 