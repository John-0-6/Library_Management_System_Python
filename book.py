class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def borrow_book(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        self.available = True

    @classmethod
    def from_dict(cls, data):
        book = cls(data["title"], data["author"])
        book.available = data["available"]
        return book

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.title} - {self.author} ({status})"