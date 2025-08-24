from abc import ABC, abstractmethod
from book import Book

class Iterator(ABC):
    @abstractmethod
    def __next__(self) -> dict:...