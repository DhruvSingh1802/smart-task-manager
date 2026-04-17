"""Tests for Task API endpoints."""
import pytest
import json
from datetime import datetime, timedelta


def test_health_check(client):
    """Test health check endpoint."""
    response = client.get('/api/')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'


def test_create_task(client):
    """Test task creation via API."""
    task_data = {
        'title': 'API Test Task',
        'description': 'Created via API',
        'priority': 'high'
    }
    
    response = client.post(
        '/api/tasks',
        data=json.dumps(task_data),
        content_type='application/json'
    )
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['title'] == 'API Test Task'
    assert data['priority'] == 'high'
    assert data['status'] == 'todo'


def test_create_task_validation_error(client):
    """Test task creation with invalid data."""
    # Missing required title
    task_data = {'description': 'No title'}
    
    response = client.post(
        '/api/tasks',
        data=json.dumps(task_data),
        content_type='application/json'
    )
    
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'error' in data


def test_get_tasks(client, sample_task):
    """Test fetching all tasks."""
    response = client.get('/api/tasks')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_single_task(client, sample_task):
    """Test fetching a single task."""
    response = client.get(f'/api/tasks/{sample_task.id}')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['id'] == sample_task.id
    assert data['title'] == sample_task.title


def test_get_nonexistent_task(client):
    """Test fetching a task that doesn't exist."""
    response = client.get('/api/tasks/99999')
    assert response.status_code == 404


def test_update_task(client, sample_task):
    """Test updating a task."""
    update_data = {
        'title': 'Updated Title',
        'priority': 'urgent'
    }
    
    response = client.patch(
        f'/api/tasks/{sample_task.id}',
        data=json.dumps(update_data),
        content_type='application/json'
    )
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['title'] == 'Updated Title'
    assert data['priority'] == 'urgent'


def test_update_task_status(client, sample_task):
    """Test updating task status."""
    response = client.patch(
        f'/api/tasks/{sample_task.id}/status',
        data=json.dumps({'status': 'in_progress'}),
        content_type='application/json'
    )
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'in_progress'


def test_delete_task(client, sample_task):
    """Test deleting a task."""
    task_id = sample_task.id
    
    response = client.delete(f'/api/tasks/{task_id}')
    assert response.status_code == 200
    
    # Verify task is deleted
    response = client.get(f'/api/tasks/{task_id}')
    assert response.status_code == 404


def test_filter_tasks_by_status(client, sample_task):
    """Test filtering tasks by status."""
    response = client.get('/api/tasks?status=todo')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert all(task['status'] == 'todo' for task in data)


def test_create_category(client):
    """Test category creation."""
    category_data = {
        'name': 'Personal',
        'color': '#10B981'
    }
    
    response = client.post(
        '/api/categories',
        data=json.dumps(category_data),
        content_type='application/json'
    )
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['name'] == 'Personal'
    assert data['color'] == '#10B981'


def test_get_categories(client, sample_category):
    """Test fetching all categories."""
    response = client.get('/api/categories')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) > 0
