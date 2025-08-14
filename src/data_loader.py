import json
from interfaces import Loader

class JsonLoader(Loader):
    def load(self, filename: str) -> list[dict]:
        try:
            with open(filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"File {filename} not found")
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON format in file {filename}")

class DataLoader:
    def __init__(self):
        self.loaders: dict[str, Loader] = {
            "json": JsonLoader(),
        }

    def load(self, filename: str, format_type: str = "json") -> list[dict]:
        loader = self.loaders.get(format_type)
        if not loader:
            raise ValueError(f"Unsupported format: {format_type}")
        return loader.load(filename)
