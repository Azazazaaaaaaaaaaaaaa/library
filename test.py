class Book:
    def __init__(self, title: str, autor: str, year: int, isbn: str):
        self.title = title
        self.autor = autor
        self.year = year
        self.isbn = isbn
    def __str__(self)-> str:
        return f"'{self.title}', автор - {self.autor}, год публикации - {self.year}, код книги - {self.isbn}"
book1 = Book("Гарри Поттер", "Дж. К. Роулинг", 1976, "978-5-17-080077-7")
print(book1)