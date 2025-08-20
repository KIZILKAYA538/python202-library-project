from __future__ import annotations
from dataclasses import asdict
from pathlib import Path
import json
from typing import List, Optional
from .models import Book

class Library:
    def __init__(self, storage_file: str = "library.json"):
        self.storage_path = Path(storage_file)
        self._books: List[Book] = []
        self.load_books()

    # --- Dosyadan oku ---
    def load_books(self) -> None:
        if self.storage_path.exists():
            try:
                data = json.loads(self.storage_path.read_text(encoding="utf-8"))
                self._books = [Book(**item) for item in data]
            except Exception:
                self._books = []
        else:
            self._books = []
            self.save_books()

    # --- Dosyaya kaydet ---
    def save_books(self) -> None:
        self.storage_path.write_text(
            json.dumps([asdict(b) for b in self._books], ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

    # --- CRUD işlemleri ---
    def add_book(self, book: Book) -> None:
        if any(b.isbn == book.isbn for b in self._books):
            self._books = [book if b.isbn == book.isbn else b for b in self._books]
        else:
            self._books.append(book)
        self.save_books()

    def remove_book(self, isbn: str) -> bool:
        before = len(self._books)
        self._books = [b for b in self._books if b.isbn != isbn]
        changed = len(self._books) != before
        if changed:
            self.save_books()
        return changed

    def list_books(self) -> List[Book]:
        return list(self._books)

    def find_book(self, isbn: str) -> Optional[Book]:
        for b in self._books:
            if b.isbn == isbn:
                return b
        return None
