from abc import ABC, abstractmethod

from iterator import Iterator
from book import Book


class Aggregate(ABC):
    @abstractmethod
    def iterator(self) -> Iterator:...
    @abstractmethod
    def get_book(self, index) -> Book:...
    @abstractmethod
    def append_book(self, book:Book) -> None:...
    @abstractmethod
    def get_length(self) -> int:...