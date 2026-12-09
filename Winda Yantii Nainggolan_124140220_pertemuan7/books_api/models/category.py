from sqlalchemy import Column, String, Text, Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel


class Category(BaseModel):
    """Model kategori buku (sisi 'one' pada relasi one-to-many)."""
    __tablename__ = 'categories'

    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)

    # Satu kategori memiliki banyak buku
    books = relationship('Book', back_populates='category')

    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.name}')>"
