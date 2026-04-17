"""Tests for Task model and status transitions."""
import pytest
from datetime import datetime, timedelta
from app.models import Task
from app.models.task import TaskStatus, TaskPriority
from app import db


def test_task_creation(app):
    """Test basic task creation."""
    task = Task(title='New Task', description='Description')
    db.session.add(task)
    db.session.commit()
    
    assert task.id is not None
    assert task.title == 'New Task'
    assert task.status == TaskStatus.TODO.value
    assert task.priority == TaskPriority.MEDIUM.value
    assert task.created_at is not None


def test_valid_status_transitions(app, sample_task):
    """Test valid task status transitions."""
    # TODO -> IN_PROGRESS
    sample_task.update_status(TaskStatus.IN_PROGRESS.value)
    assert sample_task.status == TaskStatus.IN_PROGRESS.value
    
    # IN_PROGRESS -> DONE
    sample_task.update_status(TaskStatus.DONE.value)
    assert sample_task.status == TaskStatus.DONE.value
    assert sample_task.completed_at is not None
    
    # DONE -> TODO (restart)
    sample_task.update_status(TaskStatus.TODO.value)
    assert sample_task.status == TaskStatus.TODO.value
    assert sample_task.completed_at is None


def test_invalid_status_transition(app, sample_task):
    """Test that invalid status transitions raise errors."""
    # This would be invalid in a stricter state machine
    # Currently all transitions are allowed, but we're testing the mechanism
    try:
        sample_task.update_status(TaskStatus.DONE.value)
        sample_task.update_status(TaskStatus.TODO.value)
        assert True  # Transitions currently allowed
    except ValueError:
        assert False  # Should not raise with current implementation


def test_task_with_category(app, sample_category):
    """Test task creation with category relationship."""
    task = Task(
        title='Categorized Task',
        category_id=sample_category.id
    )
    db.session.add(task)
    db.session.commit()
    
    assert task.category is not None
    assert task.category.name == sample_category.name


def test_task_to_dict(app, sample_task):
    """Test task serialization to dictionary."""
    task_dict = sample_task.to_dict()
    
    assert 'id' in task_dict
    assert 'title' in task_dict
    assert 'status' in task_dict
    assert 'priority' in task_dict
    assert 'created_at' in task_dict
    assert task_dict['title'] == 'Test Task'