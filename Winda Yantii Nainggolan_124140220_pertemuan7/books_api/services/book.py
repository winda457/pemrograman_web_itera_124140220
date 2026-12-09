from typing import List, Optional

from ..models.book import Book


class BookService:
    """Service (logika bisnis) untuk buku."""

    @staticmethod
    def get_all_books(dbsession, category_id: Optional[int] = None,
                      search: Optional[str] = None) -> List[Book]:
        """Ambil semua buku aktif, dengan filter opsional kategori & pencarian judul/penulis."""
        query = dbsession.query(Book).filter(Book.is_active.is_(True))
        if category_id is not None:
            query = query.filter(Book.category_id == category_id)
        if search:
            like = f'%{search}%'
            query = query.filter(Book.title.ilike(like) | Book.author.ilike(like))
        return query.order_by(Book.id).all()

    @staticmethod
    def get_books_by_category(dbsession, category_id: int) -> List[Book]:
        return BookService.get_all_books(dbsession, category_id=category_id)

    @staticmethod
    def get_book_by_id(dbsession, book_id: int) -> Optional[Book]:
        return dbsession.get(Book, book_id)

    @staticmethod
    def get_book_by_isbn(dbsession, isbn: str) -> Optional[Book]:
        return dbsession.query(Book).filter(Book.isbn == isbn).first()

    @staticmethod
    def create_book(dbsession, data: dict) -> Book:
        book = Book(**data)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def update_book(dbsession, book: Book, data: dict) -> Book:
        for field, value in data.items():
            setattr(book, field, value)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def delete_book(dbsession, book: Book) -> None:
        """Soft delete buku."""
        book.is_active = False
        dbsession.add(book)
        dbsession.flush()
