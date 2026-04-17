"""Task validation schemas with comprehensive validation rules."""
from marshmallow import Schema, fields, validate, validates, ValidationError
from datetime import datetime, timezone
from app.models.task import TaskStatus, TaskPriority


class TaskSchema(Schema):
    """Schema for task serialization (output)."""
    
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    description = fields.Str(allow_none=True)
    status = fields.Str()
    priority = fields.Str()
    due_date = fields.DateTime(allow_none=True)
    category_id = fields.Int(allow_none=True)
    category = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
    completed_at = fields.DateTime(dump_only=True, allow_none=True)


class TaskCreateSchema(Schema):
    """Schema for creating a new task with validation."""
    
    title = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=200, error='Title must be 1-200 characters')
    )
    description = fields.Str(
        allow_none=True,
        validate=validate.Length(max=2000, error='Description cannot exceed 2000 characters')
    )
    priority = fields.Str(
        validate=validate.OneOf(
            [p.value for p in TaskPriority],
            error=f'Priority must be one of: {[p.value for p in TaskPriority]}'
        ),
        missing=TaskPriority.MEDIUM.value
    )
    due_date = fields.DateTime(allow_none=True)
    category_id = fields.Int(allow_none=True)
    
    @validates('due_date')
    def validate_due_date(self, value):
        if value and value < datetime.now(timezone.utc):
         raise ValidationError('Due date cannot be in the past')


class TaskUpdateSchema(Schema):
    """Schema for updating an existing task.
    
    All fields are optional to support partial updates.
    """
    
    title = fields.Str(
        validate=validate.Length(min=1, max=200, error='Title must be 1-200 characters')
    )
    description = fields.Str(
        allow_none=True,
        validate=validate.Length(max=2000, error='Description cannot exceed 2000 characters')
    )
    status = fields.Str(
        validate=validate.OneOf(
            [s.value for s in TaskStatus],
            error=f'Status must be one of: {[s.value for s in TaskStatus]}'
        )
    )
    priority = fields.Str(
        validate=validate.OneOf(
            [p.value for p in TaskPriority],
            error=f'Priority must be one of: {[p.value for p in TaskPriority]}'
        )
    )
    due_date = fields.DateTime(allow_none=True)
    category_id = fields.Int(allow_none=True)
    
    @validates('due_date')
    def validate_due_date(self, value):
        """Validate due date is not in the past."""
        if value and value < datetime.utcnow():
            raise ValidationError('Due date cannot be in the past')