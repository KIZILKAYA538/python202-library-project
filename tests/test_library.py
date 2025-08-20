import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from library.storage import Library
from library.models import Book

def test_add_list_find_remove(tmp_path):
    libfile = tmp_path / "library.json"
    lib = Library(str(libfile))
    assert lib.list_books() == []

    book = Book(title="Test", author="Author", isbn="123")
    lib.add_book(book)

    assert len(lib.list_books()) == 1
    assert lib.find_book("123").title == "Test"

    # persistence testi
    lib2 = Library(str(libfile))
    assert len(lib2.list_books()) == 1
    assert lib2.find_book("123").author == "Author"

    assert lib.remove_book("123") is True
    assert lib.remove_book("not-exist") is False
