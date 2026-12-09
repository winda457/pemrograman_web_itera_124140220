import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from webtest import TestApp

from books_api import main
from books_api.models.meta import Base


@pytest.fixture(scope='session')
def dbengine():
    """Engine SQLite in-memory (TIDAK menyentuh PostgreSQL development)."""
    engine = create_engine(
        'sqlite://',
        connect_args={'check_same_thread': False},
        poolclass=StaticPool,
    )
    yield engine
    engine.dispose()


@pytest.fixture(autouse=True)
def fresh_tables(dbengine):
    """Buat tabel baru yang bersih sebelum setiap test."""
    Base.metadata.drop_all(dbengine)
    Base.metadata.create_all(dbengine)
    yield


@pytest.fixture
def dbsession(dbengine):
    """Session untuk test model (langsung ke database)."""
    session = sessionmaker(bind=dbengine)()
    yield session
    session.rollback()
    session.close()


@pytest.fixture
def testapp(dbengine):
    """Aplikasi Pyramid lengkap yang dibungkus WebTest."""
    app = main({}, **{'sqlalchemy.url': 'sqlite://', 'dbengine': dbengine})
    return TestApp(app)


@pytest.fixture
def category(testapp):
    """Satu kategori contoh yang dibuat lewat API."""
    res = testapp.post_json('/api/v1/categories', {'name': 'Pemrograman'})
    return res.json


@pytest.fixture
def book(testapp, category):
    """Satu buku contoh yang dibuat lewat API."""
    res = testapp.post_json('/api/v1/books', {
        'title': 'Python Dasar',
        'author': 'Budi Santoso',
        'isbn': '9786020000011',
        'price': 85000,
        'stock': 10,
        'category_id': category['id'],
    })
    return res.json
