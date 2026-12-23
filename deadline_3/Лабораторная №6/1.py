class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f'"{self.title}" ({self.author}, {self.year})'

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r}, {self.year!r})"


if __name__ == "__main__":
    book = Book("1984", "George Orwell", 1949)
    print(book)
    print(repr(book))
