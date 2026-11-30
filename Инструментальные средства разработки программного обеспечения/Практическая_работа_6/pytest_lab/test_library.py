from library import Book
from library import Library
import pytest

def test_book_creation():
    book = Book("Война и мир", "Толстой", 1869, 3)
    assert book.title == "Война и мир"
    assert book.author == "Толстой"
    assert book.year == 1869
    assert book.copies == 3

def test_add_book():
    lib = Library()
    assert lib.is_empty() is True
    book = Book("Преступление и наказание", "Достоевский", 1866)
    lib.add_book(book)
    assert lib.is_empty() is False

def test_remove_book():
    lib = Library()
    book = Book("Идиот", "Достоевский", 1869)
    lib.add_book(book)
    result = lib.remove_book("Идиот")
    assert result is True
    assert lib.is_empty() is True

@pytest.fixture

def sample_library():
    lib = Library()
    lib.add_book(Book("Книга 1", "Автор А", 2000, 2))
    lib.add_book(Book("Книга 2", "Автор Б", 2010, 1))
    lib.add_book(Book("Книга 3", "Автор А", 2020, 5))
    return lib

@pytest.mark.parametrize("start, end, expected_count", [
    (1990, 2005, 1),  # диапазон, в который попадает одна книга (2000)
    (2000, 2010, 2),  # диапазон, в который попадают две книги (2000 и 2010)
    (2010, 2020, 2),  # диапазон, в который попадают две книги (2010 и 2020)
    (2021, 2030, 0),  # диапазон, в который не попадает ни одна книга
    (2000, 2000, 1),  # граничный случай: начало и конец совпадают (книга 2000)
])

def test_find_by_year_range(sample_library, start, end, expected_count):
    result = sample_library.find_by_year_range(start, end)
    assert len(result) == expected_count

def test_book_empty_title_raises():
    with pytest.raises(ValueError, match="Название"):
        Book("", "Автор", 2000)

def test_book_negative_year_raises():
    with pytest.raises(ValueError, match="Год"):
        Book("Книга", "Автор", -1)

def test_find_by_year_range_invalid_range_raises(sample_library):
    with pytest.raises(ValueError, match="Начало диапазона"):
        sample_library.find_by_year_range(2020, 2000)

def test_add_non_book_raises():
    lib = Library()
    with pytest.raises(TypeError):
        lib.add_book("не книга")

@pytest.mark.slow

def test_total_copies_large_library():
    lib = Library()
    for i in range(100):
        lib.add_book(Book(f"Книга {i}", "Автор", 2000, 1))
    assert lib.total_copies() == 100

def test_find_by_author_case_insensitive(sample_library):
    result = sample_library.find_by_author("автор а")
    assert len(result) == 2

def test_remove_nonexistent_book_returns_false():
    lib = Library()
    assert lib.remove_book("Несуществующая книга") is False
