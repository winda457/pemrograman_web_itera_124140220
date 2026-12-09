import sys

import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.category import Category
from ..models.book import Book


SEED_CATEGORIES = [
    {'name': 'Pemrograman', 'description': 'Buku seputar pemrograman dan rekayasa perangkat lunak'},
    {'name': 'Basis Data', 'description': 'Buku seputar desain dan manajemen basis data'},
    {'name': 'Jaringan', 'description': 'Buku seputar jaringan komputer'},
]

SEED_BOOKS = [
    {'title': 'Python Dasar', 'author': 'Budi Santoso', 'isbn': '9786020000011',
     'description': 'Pengantar pemrograman Python', 'price': 85000, 'stock': 10,
     'category': 'Pemrograman'},
    {'title': 'Web dengan Pyramid', 'author': 'Siti Aminah', 'isbn': '9786020000028',
     'description': 'Membangun REST API dengan Pyramid', 'price': 120000, 'stock': 5,
     'category': 'Pemrograman'},
    {'title': 'PostgreSQL untuk Pemula', 'author': 'Andi Wijaya', 'isbn': '9786020000035',
     'description': 'Belajar PostgreSQL dari nol', 'price': 95000, 'stock': 8,
     'category': 'Basis Data'},
    {'title': 'SQLAlchemy ORM', 'author': 'Dewi Lestari', 'isbn': '9786020000042',
     'description': 'Pemetaan objek-relasional dengan SQLAlchemy', 'price': 110000, 'stock': 7,
     'category': 'Basis Data'},
    {'title': 'Jaringan Komputer Modern', 'author': 'Rudi Hartono', 'isbn': '9786020000059',
     'description': 'Konsep dasar jaringan komputer', 'price': 99000, 'stock': 12,
     'category': 'Jaringan'},
]


def main(argv=None):
    """Seeding data awal (idempoten: aman dijalankan berulang kali)."""
    argv = argv if argv is not None else sys.argv
    config_uri = argv[1] if len(argv) > 1 else 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)

        categories = {}
        for item in SEED_CATEGORIES:
            category = dbsession.query(Category).filter_by(name=item['name']).first()
            if not category:
                category = Category(**item)
                dbsession.add(category)
                dbsession.flush()
            categories[item['name']] = category

        for item in SEED_BOOKS:
            if dbsession.query(Book).filter_by(isbn=item['isbn']).first():
                continue
            data = dict(item)
            category = categories[data.pop('category')]
            dbsession.add(Book(category_id=category.id, **data))

    print('Seeding selesai.')


if __name__ == '__main__':
    main()
