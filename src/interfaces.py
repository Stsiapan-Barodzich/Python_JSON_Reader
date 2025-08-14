from abc import ABC, abstractmethod

class Exporter(ABC):
    @abstractmethod
    def export(self, data: list[dict], filename: str) -> None:
        pass

class Loader(ABC):
    @abstractmethod
    def load(self, filename: str) -> list[dict]:
        pass