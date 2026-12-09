from marshmallow import Schema, fields, validate


class CategorySchema(Schema):
    """Schema untuk validasi & serialisasi data kategori."""
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class CategoryCreateSchema(CategorySchema):
    """Schema untuk POST kategori."""
    pass


class CategoryUpdateSchema(Schema):
    """Schema untuk PUT kategori (parsial)."""
    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()
