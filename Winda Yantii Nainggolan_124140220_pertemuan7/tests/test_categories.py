def test_home(testapp):
    res = testapp.get('/')
    assert res.status_code == 200
    assert res.json['status'] == 'ok'


def test_create_category(testapp):
    res = testapp.post_json('/api/v1/categories',
                            {'name': 'Pemrograman', 'description': 'Buku coding'})
    assert res.status_code == 201
    assert res.json['id'] is not None
    assert res.json['name'] == 'Pemrograman'
    assert res.json['is_active'] is True


def test_create_category_validation_error(testapp):
    res = testapp.post_json('/api/v1/categories', {'name': 'A'}, status=400)
    assert 'name' in res.json['errors']


def test_create_category_duplicate_name(testapp, category):
    res = testapp.post_json('/api/v1/categories', {'name': 'Pemrograman'}, status=400)
    assert 'already exists' in res.json['errors']['name'][0]


def test_list_categories(testapp, category):
    res = testapp.get('/api/v1/categories')
    assert res.status_code == 200
    assert len(res.json) == 1
    assert res.json[0]['name'] == 'Pemrograman'


def test_get_category_detail(testapp, category):
    res = testapp.get(f"/api/v1/categories/{category['id']}")
    assert res.json['name'] == 'Pemrograman'


def test_get_category_not_found(testapp):
    testapp.get('/api/v1/categories/999', status=404)


def test_update_category(testapp, category):
    res = testapp.put_json(f"/api/v1/categories/{category['id']}",
                           {'description': 'Deskripsi baru'})
    assert res.status_code == 200
    assert res.json['description'] == 'Deskripsi baru'
    assert res.json['name'] == 'Pemrograman'  # field lain tidak berubah


def test_delete_category_soft_delete(testapp, category):
    testapp.delete(f"/api/v1/categories/{category['id']}", status=204)
    testapp.get(f"/api/v1/categories/{category['id']}", status=404)
    assert testapp.get('/api/v1/categories').json == []


def test_delete_category_with_active_books_is_rejected(testapp, category, book):
    res = testapp.delete(f"/api/v1/categories/{category['id']}", status=409)
    assert 'active books' in res.json['errors']['detail'][0]


def test_list_books_of_category(testapp, category, book):
    res = testapp.get(f"/api/v1/categories/{category['id']}/books")
    assert len(res.json) == 1
    assert res.json[0]['isbn'] == '9786020000011'
