"""Category validation schemas."""
from marshmallow import Schema, fields, validate, ValidationError


class CategorySchema(Schema):
    """Schema for category serialization."""
    
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    color = fields.Str(
        validate=validate.Regexp(r'^#[0-9A-Fa-f]{6}$', error='Invalid hex color code'),
        missing='#6B7280'
    )
    created_at = fields.DateTime(dump_only=True)
    task_count = fields.Int(dump_only=True)


class CategoryCreateSchema(Schema):
    """Schema for creating a category."""
    
    name = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=50, error='Name must be 1-50 characters')
    )
    color = fields.Str(
        validate=validate.Regexp(
            r'^#[0-9A-Fa-f]{6}$',
            error='Color must be a valid hex code (e.g., #FF5733)'
        ),
        missing='#6B7280'
    )