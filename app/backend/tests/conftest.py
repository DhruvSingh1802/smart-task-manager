"""Test configuration and fixtures."""
import pytest
from app import create_app, db
from app.models import Task, Category
from datetime import datetime, timedelta


@pytest.fixture
def app():
    """Create application for testing."""
    app = create_app('testing')
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()


@pytest.fixture
def sample_category(app):
    """Create a sample category for testing."""
    category = Category(name='Work', color='#3B82F6')
    db.session.add(category)
    db.session.commit()
    return category


@pytest.fixture
def sample_task(app, sample_category):
    """Create a sample task for testing."""
    task = Task(
        title='Test Task',
        description='Test description',
        priority='medium',
        due_date=datetime.utcnow() + timedelta(days=5),
        category_id=sample_category.id
    )
    db.session.add(task)
    db.session.commit()
    return task