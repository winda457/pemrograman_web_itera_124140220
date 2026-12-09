from marshmallow import Schema, fields, validate

from .category import CategorySchema


class BookSchema(Schema):
    """Schema untuk validasi & serialisasi data buku."""
    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=2, max=200))
    author = fields.String(required=True, validate=validate.Length(min=2, max=100))
    isbn = fields.String(required=True, validate=validate.Length(min=10, max=20))
    description = fields.String(validate=validate.Length(max=1000), allow_none=True)
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    stock = fields.Integer(validate=validate.Range(min=0))
    is_active = fields.Boolean()
    category_id = fields.Integer(required=True)
    # Data kategori ikut ditampilkan pada respons (read-only)
    category = fields.Nested(CategorySchema, only=('id', 'name'), dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class BookCreateSchema(BookSchema):
    """Schema untuk POST buku."""
    pass


class BookUpdateSchema(Schema):
    """Schema untuk PUT buku (parsial, ISBN tidak boleh diubah)."""
    title = fields.String(validate=validate.Length(min=2, max=200))
    author = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=1000), allow_none=True)
    price = fields.Float(validate=validate.Range(min=0.01))
    stock = fields.Integer(validate=validate.Range(min=0))
    is_active = fields.Boolean()
    category_id = fields.Integer()
