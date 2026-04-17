"""Task business logic service.

Separates business logic from HTTP layer for better testability.
"""
from app import db
from app.models import Task, Category
from app.models.task import TaskStatus
from app.services.priority_service import PriorityService
from sqlalchemy.exc import SQLAlchemyError
import logging

logger = logging.getLogger(__name__)


class TaskService:
    """Service layer for task operations.
    
    Encapsulates business logic and database operations.
    """
    
    @staticmethod
    def create_task(data):
        """Create a new task with priority calculation.
        
        Args:
            data: Dictionary with task data (validated by schema)
            
        Returns:
            Task: Created task instance
            
        Raises:
            ValueError: If category doesn't exist
            SQLAlchemyError: If database operation fails
        """
        # Validate category exists if provided
        if data.get('category_id'):
            category = Category.query.get(data['category_id'])
            if not category:
                raise ValueError(f"Category with id {data['category_id']} not found")
        
        # Calculate priority if not manually set
        priority = PriorityService.calculate_priority(
            due_date=data.get('due_date'),
            manual_priority=data.get('priority')
        )
        
        # Create task
        task = Task(
            title=data['title'],
            description=data.get('description'),
            priority=priority.value,
            due_date=data.get('due_date'),
            category_id=data.get('category_id')
        )
        
        try:
            db.session.add(task)
            db.session.commit()
            logger.info(f'Created task: {task.id} - {task.title}')
            return task
        except SQLAlchemyError as e:
            db.session.rollback()
            logger.error(f'Error creating task: {e}')
            raise
    
    @staticmethod
    def update_task(task_id, data):
        """Update an existing task.
        
        Args:
            task_id: Task ID
            data: Dictionary with updated fields
            
        Returns:
            Task: Updated task instance
            
        Raises:
            ValueError: If task not found or invalid transition
            SQLAlchemyError: If database operation fails
        """
        task = Task.query.get(task_id)
        if not task:
            raise ValueError(f'Task {task_id} not found')
        
        # Validate category if being updated
        if 'category_id' in data and data['category_id']:
            category = Category.query.get(data['category_id'])
            if not category:
                raise ValueError(f"Category with id {data['category_id']} not found")
        
        # Handle status update with validation
        if 'status' in data:
            try:
                task.update_status(data['status'])
            except ValueError as e:
                raise ValueError(str(e))
        
        # Update other fields
        for field in ['title', 'description', 'priority', 'due_date', 'category_id']:
            if field in data:
                setattr(task, field, data[field])
        
        # Recalculate priority if due_date changed and priority not manually set
        if 'due_date' in data and 'priority' not in data:
            priority = PriorityService.calculate_priority(task.due_date)
            task.priority = priority.value
        
        try:
            db.session.commit()
            logger.info(f'Updated task: {task.id}')
            return task
        except SQLAlchemyError as e:
            db.session.rollback()
            logger.error(f'Error updating task: {e}')
            raise
    
    @staticmethod
    def delete_task(task_id):
        """Delete a task.
        
        Args:
            task_id: Task ID
            
        Returns:
            bool: True if deleted successfully
            
        Raises:
            ValueError: If task not found
            SQLAlchemyError: If database operation fails
        """
        task = Task.query.get(task_id)
        if not task:
            raise ValueError(f'Task {task_id} not found')
        
        try:
            db.session.delete(task)
            db.session.commit()
            logger.info(f'Deleted task: {task_id}')
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            logger.error(f'Error deleting task: {e}')
            raise
    
    @staticmethod
    def get_tasks(status=None, category_id=None, priority=None):
        """Get tasks with optional filtering.
        
        Args:
            status: Filter by status
            category_id: Filter by category
            priority: Filter by priority
            
        Returns:
            List[Task]: Filtered tasks
        """
        query = Task.query
        
        if status:
            query = query.filter_by(status=status)
        if category_id:
            query = query.filter_by(category_id=category_id)
        if priority:
            query = query.filter_by(priority=priority)
        
        return query.order_by(Task.created_at.desc()).all()
    
    @staticmethod
    def get_task(task_id):
        """Get a single task by ID.
        
        Args:
            task_id: Task ID
            
        Returns:
            Task: Task instance or None
        """
        return Task.query.get(task_id)