from abc import ABC, abstractmethod


class PrintInterface(ABC):
    @abstractmethod
    def print_week(self) -> None:...
    @abstractmethod
    def print_strong(self) -> None:...