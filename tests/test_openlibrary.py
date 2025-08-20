from library.openlibrary import OpenLibraryClient

def test_fetch_book_by_isbn(monkeypatch):
    client = OpenLibraryClient()

    # _get metodunu sahte fonksiyonla değiştir
    def fake_get(self, path):
        if path.startswith('/isbn/'):
            return {
                'title': 'Fake Title',
                'authors': [{'key': '/authors/OL1A'}]
            }
        elif path.startswith('/authors/OL1A'):
            return {'name': 'Jane Doe'}
        raise AssertionError('unexpected path')

    monkeypatch.setattr(OpenLibraryClient, '_get', fake_get)

    data = client.fetch_book_by_isbn('999')
    assert data['title'] == 'Fake Title'
    assert data['authors'] == ['Jane Doe']
    assert data['isbn'] == '999'
