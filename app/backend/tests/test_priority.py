"""Tests for Priority Service."""
import pytest
from datetime import datetime, timedelta
from app.services import PriorityService
from app.models.task import TaskPriority


def test_priority_urgent_within_24h():
    """Test urgent priority for tasks due within 24 hours."""
    due_date = datetime.utcnow() + timedelta(hours=12)
    priority = PriorityService.calculate_priority(due_date=due_date)
    assert priority == TaskPriority.URGENT


def test_priority_high_within_3_days():
    """Test high priority for tasks due within 3 days."""
    due_date = datetime.utcnow() + timedelta(days=2)
    priority = PriorityService.calculate_priority(due_date=due_date)
    assert priority == TaskPriority.HIGH


def test_priority_medium_within_7_days():
    """Test medium priority for tasks due within 7 days."""
    due_date = datetime.utcnow() + timedelta(days=5)
    priority = PriorityService.calculate_priority(due_date=due_date)
    assert priority == TaskPriority.MEDIUM


def test_priority_low_after_7_days():
    """Test low priority for tasks due after 7 days."""
    due_date = datetime.utcnow() + timedelta(days=10)
    priority = PriorityService.calculate_priority(due_date=due_date)
    assert priority == TaskPriority.LOW


def test_priority_low_no_due_date():
    """Test low priority when no due date is set."""
    priority = PriorityService.calculate_priority(due_date=None)
    assert priority == TaskPriority.LOW


def test_priority_urgent_past_due():
    """Test urgent priority for past due tasks."""
    due_date = datetime.utcnow() - timedelta(days=1)
    priority = PriorityService.calculate_priority(due_date=due_date)
    assert priority == TaskPriority.URGENT


def test_manual_priority_override():
    """Test that manual priority overrides auto-calculation."""
    due_date = datetime.utcnow() + timedelta(days=10)  # Would be LOW
    priority = PriorityService.calculate_priority(
        due_date=due_date,
        manual_priority='urgent'
    )
    assert priority == TaskPriority.URGENT


def test_priority_colors():
    """Test priority color mapping."""
    assert PriorityService.get_priority_color(TaskPriority.URGENT) == '#EF4444'
    assert PriorityService.get_priority_color(TaskPriority.HIGH) == '#F59E0B'
    assert PriorityService.get_priority_color(TaskPriority.MEDIUM) == '#3B82F6'
    assert PriorityService.get_priority_color(TaskPriority.LOW) == '#6B7280'