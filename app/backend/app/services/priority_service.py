"""Priority calculation service.

Implements business logic for automatic priority calculation based on:
- Due date urgency
- User-provided priority override
"""
from datetime import datetime, timedelta
from app.models.task import TaskPriority
import logging

logger = logging.getLogger(__name__)


class PriorityService:
    """Service for calculating task priority based on due date.
    
    Priority Calculation Rules:
    - URGENT: Due within 24 hours
    - HIGH: Due within 3 days
    - MEDIUM: Due within 7 days
    - LOW: Due after 7 days or no due date
    
    User can override auto-calculated priority.
    """
    
    @staticmethod
    def calculate_priority(due_date=None, manual_priority=None):
        """Calculate task priority based on due date and manual override.
        
        Args:
            due_date: Task due date (datetime)
            manual_priority: User-specified priority override (str)
            
        Returns:
            TaskPriority: Calculated or overridden priority
        """
        # Manual override takes precedence
        if manual_priority:
            try:
                return TaskPriority(manual_priority)
            except ValueError:
                logger.warning(f'Invalid manual priority: {manual_priority}')
        
        # Auto-calculate based on due date
        if not due_date:
            return TaskPriority.LOW
        
        now = datetime.utcnow()
        time_until_due = due_date - now
        
        if time_until_due < timedelta(hours=0):
            # Past due - treat as urgent
            return TaskPriority.URGENT
        elif time_until_due < timedelta(days=1):
            return TaskPriority.URGENT
        elif time_until_due < timedelta(days=3):
            return TaskPriority.HIGH
        elif time_until_due < timedelta(days=7):
            return TaskPriority.MEDIUM
        else:
            return TaskPriority.LOW
    
    @staticmethod
    def get_priority_color(priority):
        """Get UI color for priority level.
        
        Args:
            priority: TaskPriority enum or string
            
        Returns:
            str: Hex color code
        """
        color_map = {
            TaskPriority.URGENT.value: '#EF4444',  # Red
            TaskPriority.HIGH.value: '#F59E0B',    # Orange
            TaskPriority.MEDIUM.value: '#3B82F6',  # Blue
            TaskPriority.LOW.value: '#6B7280'      # Gray
        }
        
        priority_value = priority.value if isinstance(priority, TaskPriority) else priority
        return color_map.get(priority_value, '#6B7280')
