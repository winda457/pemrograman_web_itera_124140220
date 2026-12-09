from typing import List, Optional

from ..models.category import Category
from ..models.book import Book


class CategoryService:
    """Service (logika bisnis) untuk kategori."""

    @staticmethod
    def get_all_categories(dbsession) -> List[Category]:
        """Ambil semua kategori aktif."""
        return (
            dbsession.query(Category)
            .filter(Category.is_active.is_(True))
            .order_by(Category.id)
            .all()
        )

    @staticmethod
    def get_category_by_id(dbsession, category_id: int) -> Optional[Category]:
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_category_by_name(dbsession, name: str) -> Optional[Category]:
        return dbsession.query(Category).filter(Category.name == name).first()

    @staticmethod
    def count_active_books(dbsession, category: Category) -> int:
        """Hitung buku aktif pada sebuah kategori (aturan bisnis delete)."""
        return (
            dbsession.query(Book)
            .filter(Book.category_id == category.id, Book.is_active.is_(True))
            .count()
        )

    @staticmethod
    def create_category(dbsession, data: dict) -> Category:
        category = Category(**data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update_category(dbsession, category: Category, data: dict) -> Category:
        for field, value in data.items():
            setattr(category, field, value)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def delete_category(dbsession, category: Category) -> None:
        """Soft delete kategori."""
        category.is_active = False
        dbsession.add(category)
        dbsession.flush()
