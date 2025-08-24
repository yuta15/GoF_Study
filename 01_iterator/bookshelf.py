from book_shelf_iterator import BookShelfIterator
from book import Book


class BookShelf:
    def __init__(self):
        self.books:list[Book] = []
        self.last: int = 0

    def get_book(self, index) -> Book:
        return self.books[index]

    def append_book(self, book:Book)->None:
        self.books.append(book)
        self.last += 1

    def get_length(self):
        return self.last

    def __iter__(self):
        return BookShelfIterator(self)

