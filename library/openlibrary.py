from __future__ import annotations
import httpx
from typing import Dict, Any, List

BASE = "https://openlibrary.org"

class OpenLibraryClient:
    def __init__(self, timeout: float = 8.0):
        self.timeout = timeout

    def _get(self, path: str) -> Dict[str, Any]:
        url = f"{BASE}{path}"
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.get(url)
            resp.raise_for_status()
            return resp.json()

    def fetch_book_by_isbn(self, isbn: str) -> Dict[str, Any]:
        """ISBN ile kitap bilgisi getirir (title, authors list, isbn)."""
        data = self._get(f"/isbn/{isbn}.json")
        title = data.get("title", "").strip()
        authors: List[str] = []

        # yazar isimlerini ayrı istekle çek
        for a in data.get("authors", []):
            key = a.get("key")  # örn: "/authors/OL23919A"
            if not key:
                continue
            try:
                adata = self._get(f"{key}.json")
                name = adata.get("name")
                if name:
                    authors.append(name.strip())
            except httpx.HTTPError:
                continue

        # fallback: bazen "by_statement" alanı var
        if not authors and data.get("by_statement"):
            authors = [data["by_statement"]]

        return {"title": title, "authors": authors or ["Unknown"], "isbn": isbn}
