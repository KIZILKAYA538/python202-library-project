from library.openlibrary import OpenLibraryClient
from library.storage import Library
from library.models import Book
import sys

def prompt_menu() -> str:
    print("""\n--- Library Menu ---
1. Kitap Ekle (ISBN ile)
2. Kitap Sil
3. Kitapları Listele
4. Kitap Ara
5. Çıkış
""")
    return input("Seçiminiz: ").strip()

def add_book_flow(lib: Library, client: OpenLibraryClient) -> None:
    isbn = input("ISBN: ").strip()
    if not isbn:
        print("Geçersiz ISBN.")
        return
    try:
        payload = client.fetch_book_by_isbn(isbn)
        author = ", ".join(payload["authors"])
        book = Book(title=payload["title"], author=author, isbn=isbn)
        lib.add_book(book)
        print(f"Eklendi: {book}")
    except Exception:
        print("Kitap bulunamadı ya da ağ hatası oluştu.")
        choice = input("Manuel eklemek ister misiniz? (e/h): ").strip().lower()
        if choice == 'e':
            title = input("Başlık: ").strip()
            author = input("Yazar: ").strip()
            if title and author:
                lib.add_book(Book(title=title, author=author, isbn=isbn))
                print("Manuel olarak eklendi.")
            else:
                print("Eksik bilgi nedeniyle eklenmedi.")


def remove_book_flow(lib: Library) -> None:
    isbn = input("Silinecek ISBN: ").strip()
    print("Silindi." if lib.remove_book(isbn) else "Bulunamadı.")

def list_books_flow(lib: Library) -> None:
    books = lib.list_books()
    if not books:
        print("Kütüphane boş.")
        return
    for b in books:
        print(f"- {b}")

def find_book_flow(lib: Library) -> None:
    isbn = input("Aranan ISBN: ").strip()
    b = lib.find_book(isbn)
    print(b if b else "Bulunamadı.")

def main() -> None:
    lib = Library("library.json")
    client = OpenLibraryClient()
    while True:
        choice = prompt_menu()
        if choice == '1':
            add_book_flow(lib,client)
        elif choice == '2':
            remove_book_flow(lib)
        elif choice == '3':
            list_books_flow(lib)
        elif choice == '4':
            find_book_flow(lib)
        elif choice == '5':
            print("Güle güle!")
            sys.exit(0)
        else:
            print("Geçersiz seçim.")

if __name__ == "__main__":
    main()
