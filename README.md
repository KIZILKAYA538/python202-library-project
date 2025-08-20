# 📚 Python 202 Library Project

Bu proje **Global AI Hub Python 202 Bootcamp** kapsamında geliştirilmiştir.  
Amaç, bir kütüphane yönetim sistemi kurarak kitap ekleme, silme, listeleme işlemlerini hem **komut satırı** hem de **REST API** üzerinden yapabilmektir.  

---

## 🚀 Özellikler
- 📖 Kitap ekleme (manuel giriş veya ISBN üzerinden OpenLibrary API ile)  
- 📑 Kitap listeleme  
- ❌ ISBN ile kitap silme  
- ⚡ REST API (FastAPI ile)  
- ✅ Pytest ile otomatik testler  

---

## 🛠️ Kullanılan Teknolojiler
- Python 3.12  
- FastAPI  
- Uvicorn  
- HTTPX  
- Pytest  
- Pydantic  

---

## 📂 Proje Yapısı
python202-library-project/
library/
init.py
models.py
storage.py
openlibrary.py
tests/
test_library.py
test_openlibrary.py
test_api.py
main.py
api.py
requirements.txt
README.md
.gitignore


---

## ⚙️ Kurulum ve Çalıştırma

### 1. Ortamı Hazırla
```bash
git clone https://github.com/<kullanıcı-adı>/python202-library-project.git
cd python202-library-project
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows
pip install -r requirements.txt

### 1. Testleri Çalıştır
pytest -q

###Beklenen çıktı:

......                                                                   [100%]
6 passed in 0.17s

### 3.API'yi Başlat
uvicorn api:app --reload

### Sonrada tarayıcıda aç:
👉 http://127.0.0.1:8000/docs


###Örnek API Kullanımı

## Kitap Ekle (POST/books)

{
  "title": "The Pragmatic Programmer",
  "author": "Andrew Hunt, David Thomas",
  "isbn": "9780135957059"
}


### Kitapları Listele(GET/books)
[
  "The Pragmatic Programmer by Andrew Hunt, David Thomas (ISBN: 9780135957059)"
]


###Kitap Sil(DELETE/{isbn})
{
  "message": "Book with ISBN 9780135957059 deleted"
}

🏆 Katkıda Bulunanlar
Gamze Kızılkaya – Developer 👩‍💻




