class Book:
    """Книга в библиотеке."""
    def __init__(self, title: str, author: str, year: int, copies: int = 1):
        if not title or not author:
            raise ValueError("Название и автор не могут быть пустыми")
        if year < 0:
            raise ValueError("Год не может быть отрицательным")
        if copies < 0:
            raise ValueError("Количество копий не может быть отрицательным")
        self.title = title
        self.author = author
        self.year = year
        self.copies = copies
    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r})"

class Library:
    """Библиотека, управляющая коллекцией книг."""
    def __init__(self):
        self._books = []
    def get_all_books(self) -> list:
        """Возвращает список всех книг в каталоге."""
        return list(self._books)   # копия, чтобы не давать доступ к внутреннему списку
    def print_all_books(self) -> None:
        """Выводит все книги на экран."""
        if self.is_empty():
            print("Библиотека пуста")
            return
        for book in self._books:
            print(f"{book.title} — {book.author}, {book.year} г., копий: {book.copies}")
    def add_book(self, book: Book) -> None:
        """Добавляет книгу в каталог."""
        if not isinstance(book, Book):
            raise TypeError("Можно добавлять только объекты Book")
        self._books.append(book)
    def find_by_author(self, author: str) -> list:
        """Возвращает список книг указанного автора."""
        return [b for b in self._books if b.author.lower() == author.lower()]
    def find_by_year_range(self, start: int, end: int) -> list:
        """Возвращает книги, изданные в диапазоне лет [start, end]."""
        if start > end:
            raise ValueError("Начало диапазона не может быть больше конца")
        return [b for b in self._books if start <= b.year <= end]
    def total_copies(self) -> int:
        """Возвращает общее количество копий всех книг."""
        return sum(b.copies for b in self._books)
    def remove_book(self, title: str) -> bool:
        """Удаляет книгу по названию. Возвращает True, если книга была найдена."""
        for i, book in enumerate(self._books):
            if book.title.lower() == title.lower():
                del self._books[i]
                return True
        return False
    def is_empty(self) -> bool:
        """Проверяет, пуст ли каталог."""
        return len(self._books) == 0
