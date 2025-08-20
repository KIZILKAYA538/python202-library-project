from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from library.storage import Library
from library.openlibrary import OpenLibraryClient
from library.models import Book

app = FastAPI(title="Library API", version="1.0.0")

# Uygulama boyunca kullanılacak nesneler
lib = Library()
client = OpenLibraryClient()


@app.get("/")
def root():
    """
    Ana sayfa endpoint
    """
    return {"message": "Library API is running"}


@app.get("/favicon.ico")
def favicon():
    """
    Tarayıcı favicon isteği için basit cevap
    """
    return JSONResponse(content={"message": "No favicon, just API 😅"})


@app.get("/books")
def list_books():
    """Tüm kitapları listele"""
    return [str(book) for book in lib.list_books()]


@app.post("/books")
def add_book(book: Book):
    """Yeni kitap ekle"""
    lib.add_book(book)
    return {"message": "Book added", "book": book}


@app.post("/books/isbn/{isbn}")
def add_book_by_isbn(isbn: str):
    """ISBN ile kitap ekle (OpenLibrary API'den çeker)"""
    try:
        data = client.fetch_book_by_isbn(isbn)
        book = Book(
            title=data["title"],
            author=", ".join(data["authors"]),
            isbn=data["isbn"]
        )
        lib.add_book(book)
        return {"message": "Book added via ISBN", "book": book}
    except Exception:
        raise HTTPException(status_code=404, detail="Book not found in OpenLibrary")


@app.delete("/books/{isbn}")
def delete_book(isbn: str):
    """ISBN ile kitap sil"""
    before_count = len(lib.list_books())
    lib.remove_book(isbn)
    after_count = len(lib.list_books())

    if before_count == after_count:
        raise HTTPException(status_code=404, detail="Book not found")

    return {"message": f"Book with ISBN {isbn} deleted"}
