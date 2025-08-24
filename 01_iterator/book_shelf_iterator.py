from iterator import Iterator
from aggregate import Aggregate


class BookShelfIterator(Iterator):
    def __init__(self, book_shelf:Aggregate):
        self.bookshelf:Aggregate = book_shelf
        self.index: int = 0

    def __next__(self) -> dict:
        if self.index >= self.bookshelf.get_length():
            raise StopIteration
        book = self.bookshelf.get_book(self.index)
        self.index += 1
        return book.to_dict()