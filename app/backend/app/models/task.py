"""Task model with state machine for status transitions."""
from app import db
from datetime import datetime
from enum import Enum


class TaskStatus(str, Enum):
    """Valid task statuses - implements state machine."""
    TODO = 'todo'
    IN_PROGRESS = 'in_progress'
    DONE = 'done'
    
    @classmethod
    def valid_transitions(cls):
        """Define valid status transitions."""
        return {
            cls.TODO: [cls.IN_PROGRESS, cls.DONE],
            cls.IN_PROGRESS: [cls.TODO, cls.DONE],
            cls.DONE: [cls.TODO, cls.IN_PROGRESS]
        }
    
    @classmethod
    def can_transition(cls, from_status, to_status):
        """Check if status transition is valid."""
        if from_status == to_status:
            return True
        valid = cls.valid_transitions()
        return to_status in valid.get(from_status, [])


class TaskPriority(str, Enum):
    """Task priority levels."""
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'
    URGENT = 'urgent'


class Task(db.Model):
    """Task model with validation and state management.
    
    Attributes:
        id: Primary key
        title: Task title (required)
        description: Detailed task description
        status: Current status (todo/in_progress/done)
        priority: Priority level (low/medium/high/urgent)
        due_date: Optional deadline
        category_id: Foreign key to Category
        created_at: Creation timestamp
        updated_at: Last update timestamp
        completed_at: Completion timestamp
    """
    
    __tablename__ = 'tasks'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False, index=True)
    description = db.Column(db.Text)
    status = db.Column(
        db.String(20),
        default=TaskStatus.TODO.value,
        nullable=False,
        index=True
    )
    priority = db.Column(
        db.String(20),
        default=TaskPriority.MEDIUM.value,
        nullable=False,
        index=True
    )
    due_date = db.Column(db.DateTime)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'))
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    completed_at = db.Column(db.DateTime)
    
    # Relationships
    category = db.relationship('Category', back_populates='tasks')
    
    def __repr__(self):
        return f'<Task {self.id}: {self.title}>'
    
    def update_status(self, new_status):
        """Update task status with validation.
        
        Args:
            new_status: Target status
            
        Raises:
            ValueError: If transition is invalid
        """
        if not TaskStatus.can_transition(TaskStatus(self.status), TaskStatus(new_status)):
            raise ValueError(
                f"Invalid status transition from {self.status} to {new_status}"
            )
        
        self.status = new_status
        self.updated_at = datetime.utcnow()
        
        if new_status == TaskStatus.DONE.value:
            self.completed_at = datetime.utcnow()
        elif self.completed_at:  # Moving away from done
            self.completed_at = None
    
    def to_dict(self):
        """Convert model to dictionary."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'priority': self.priority,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'category_id': self.category_id,
            'category': self.category.to_dict() if self.category else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }
