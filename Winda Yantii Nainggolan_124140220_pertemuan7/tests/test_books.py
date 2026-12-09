def _payload(category_id, **overrides):
    data = {
        'title': 'Buku Baru',
        'author': 'Penulis Hebat',
        'isbn': '9786020000099',
        'price': 75000,
        'stock': 4,
        'category_id': category_id,
    }
    data.update(overrides)
    return data


def test_create_book(testapp, category):
    res = testapp.post_json('/api/v1/books', _payload(category['id']))
    assert res.status_code == 201
    assert res.json['category']['name'] == 'Pemrograman'  # relasi ikut tampil
    assert res.json['is_active'] is True


def test_create_book_validation_error(testapp, category):
    res = testapp.post_json('/api/v1/books',
                            _payload(category['id'], price=0, isbn='123'), status=400)
    assert 'price' in res.json['errors']
    assert 'isbn' in res.json['errors']


def test_create_book_invalid_category(testapp):
    res = testapp.post_json('/api/v1/books', _payload(999), status=400)
    assert 'category_id' in res.json['errors']


def test_create_book_duplicate_isbn(testapp, category, book):
    res = testapp.post_json('/api/v1/books',
                            _payload(category['id'], isbn=book['isbn']), status=400)
    assert 'already exists' in res.json['errors']['isbn'][0]


def test_create_book_invalid_json(testapp):
    res = testapp.post('/api/v1/books', 'bukan json',
                       content_type='application/json', status=400)
    assert 'body' in res.json['errors']


def test_list_books_with_filters(testapp, category, book):
    other = testapp.post_json('/api/v1/categories', {'name': 'Jaringan'}).json
    testapp.post_json('/api/v1/books',
                      _payload(other['id'], title='Jaringan Dasar', isbn='9786020000100'))

    assert len(testapp.get('/api/v1/books').json) == 2
    assert len(testapp.get(f"/api/v1/books?category_id={other['id']}").json) == 1
    assert len(testapp.get('/api/v1/books?search=python').json) == 1
    testapp.get('/api/v1/books?category_id=abc', status=400)


def test_get_book_detail(testapp, book):
    res = testapp.get(f"/api/v1/books/{book['id']}")
    assert res.json['title'] == 'Python Dasar'


def test_get_book_not_found(testapp):
    testapp.get('/api/v1/books/999', status=404)


def test_update_book_partial(testapp, book):
    res = testapp.put_json(f"/api/v1/books/{book['id']}",
                           {'price': 99000, 'stock': 20})
    assert res.json['price'] == 99000
    assert res.json['stock'] == 20
    assert res.json['title'] == 'Python Dasar'


def test_update_book_cannot_change_isbn(testapp, book):
    res = testapp.put_json(f"/api/v1/books/{book['id']}",
                           {'isbn': '0000000000'}, status=400)
    assert 'isbn' in res.json['errors']


def test_update_book_move_category(testapp, book):
    other = testapp.post_json('/api/v1/categories', {'name': 'Jaringan'}).json
    res = testapp.put_json(f"/api/v1/books/{book['id']}", {'category_id': other['id']})
    assert res.json['category']['name'] == 'Jaringan'


def test_delete_book_soft_delete(testapp, book):
    testapp.delete(f"/api/v1/books/{book['id']}", status=204)
    testapp.get(f"/api/v1/books/{book['id']}", status=404)
    assert testapp.get('/api/v1/books').json == []


def test_cors_preflight(testapp):
    res = testapp.options('/api/v1/books')
    assert res.headers['Access-Control-Allow-Origin'] == '*'
