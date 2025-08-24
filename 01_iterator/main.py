from bookshelf import BookShelf
from book import Book

book_shelf = BookShelf()
book_shelf.append_book(Book(name="A book"))
book_shelf.append_book(Book(name="B book"))
book_shelf.append_book(Book(name="C book"))
book_shelf.append_book(Book(name="D book"))

for b in book_shelf:
    print(b)

