from books_api.models.category import Category
from books_api.models.book import Book


def test_category_model(dbsession):
    """Category punya id otomatis, timestamp, dan is_active default True."""
    category = Category(name='Pemrograman')
    dbsession.add(category)
    dbsession.flush()

    assert category.id is not None
    assert category.created_at is not None
    assert category.is_active is True


def test_book_model_defaults(dbsession):
    category = Category(name='Basis Data')
    dbsession.add(category)
    dbsession.flush()

    book = Book(title='PostgreSQL', author='Andi', isbn='9786020000035',
                price=95000, category_id=category.id)
    dbsession.add(book)
    dbsession.flush()

    assert book.id is not None
    assert book.is_active is True
    assert book.stock == 0


def test_relationship_category_book(dbsession):
    """Relasi one-to-many: category.books <-> book.category."""
    category = Category(name='Jaringan')
    category.books.append(Book(title='Jaringan 1', author='Rudi',
                               isbn='9786020000059', price=99000))
    category.books.append(Book(title='Jaringan 2', author='Rudi',
                               isbn='9786020000060', price=89000))
    dbsession.add(category)
    dbsession.flush()

    assert len(category.books) == 2
    assert category.books[0].category is category
    assert category.books[0].category_id == category.id
