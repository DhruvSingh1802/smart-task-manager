"""Category model."""
from app import db
from datetime import datetime


class Category(db.Model):
    """Category model for organizing tasks.
    
    Attributes:
        id: Primary key
        name: Category name (unique)
        color: Hex color code for UI display
        created_at: Timestamp of creation
    """
    
    __tablename__ = 'categories'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False, index=True)
    color = db.Column(db.String(7), default='#6B7280')  # Default gray
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationship
    tasks = db.relationship('Task', back_populates='category', lazy='dynamic')
    
    def __repr__(self):
        return f'<Category {self.name}>'
    
    def to_dict(self):
        """Convert model to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'color': self.color,
            'created_at': self.created_at.isoformat(),
            'task_count': self.tasks.count()
        }