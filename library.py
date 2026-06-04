import json

from book import Book


class Library:

    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        self.books.append(Book(title, author))

    def display_books(self):
        if not self.books:
            print("No books available.")
            return

        for index, book in enumerate(self.books, start=1):
            print(f"{index}| {book}")

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title:
                if book.borrow_book():
                    print("Book Borrowed Successfully.")
                else:
                    print("Book Already Borrowed.")
                return

        print(f"No '{title}' Book Found.")

    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                book.return_book()
                print("Book Returned.")
                return

        print("Book Not Found.")

    def save_data(self, file_name):
        data = [book.to_dict() for book in self.books]

        with open(file_name, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self, file_name):
        try:
            with open(file_name, "r") as file:
                data = json.load(file)

            self.books = [
                Book.from_dict(book)
                for book in data
            ]

        except FileNotFoundError:
            self.books = []