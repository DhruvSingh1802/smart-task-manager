"""Task routes - API endpoints for task management."""

from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from app.models import Task
from app.schemas import TaskSchema, TaskCreateSchema, TaskUpdateSchema
from app.services import TaskService
import logging

logger = logging.getLogger(__name__)
bp = Blueprint('tasks', __name__)

task_schema = TaskSchema()
tasks_schema = TaskSchema(many=True)
task_create_schema = TaskCreateSchema()
task_update_schema = TaskUpdateSchema()


@bp.route('/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks with optional filtering."""
    try:
        # Get query parameters
        status = request.args.get('status')
        category_id = request.args.get('category_id', type=int)
        priority = request.args.get('priority')

        # Fetch tasks with filters
        tasks = TaskService.get_tasks(
            status=status,
            category_id=category_id,
            priority=priority
        )

        return jsonify([task.to_dict() for task in tasks]), 200

    except Exception as e:
        logger.error(f'Error fetching tasks: {e}')
        return jsonify({'error': 'Failed to fetch tasks'}), 500


@bp.route('/tasks', methods=['POST'])
def create_task():
    """Create a new task."""
    try:
        # Validate input
        data = task_create_schema.load(request.json)

    except ValidationError as e:
        return jsonify({
            'error': 'Validation failed',
            'details': e.messages
        }), 400

    try:
        # Create task using service layer
        task = TaskService.create_task(data)
        return jsonify(task_schema.dump(task)), 201

    except ValueError as e:
        return jsonify({'error': str(e)}), 400

    except Exception as e:
        logger.error(f'Error creating task: {e}')
        return jsonify({'error': 'Failed to create task'}), 500


@bp.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task by ID."""
    task = TaskService.get_task(task_id)

    if not task:
        return jsonify({'error': 'Task not found'}), 404

    return jsonify(task.to_dict()), 200


@bp.route('/tasks/<int:task_id>', methods=['PUT', 'PATCH'])
def update_task(task_id):
    """Update an existing task."""
    try:
        # Validate input
        data = task_update_schema.load(request.json, partial=True)

    except ValidationError as e:
        return jsonify({
            'error': 'Validation failed',
            'details': e.messages
        }), 400

    try:
        # Update task using service layer
        task = TaskService.update_task(task_id, data)
        return jsonify(task.to_dict()), 200

    except ValueError as e:
        return jsonify({'error': str(e)}), 400

    except Exception as e:
        logger.error(f'Error updating task: {e}')
        return jsonify({'error': 'Failed to update task'}), 500


@bp.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task."""
    try:
        TaskService.delete_task(task_id)
        return jsonify({'message': 'Task deleted successfully'}), 200

    except ValueError as e:
        return jsonify({'error': str(e)}), 404

    except Exception as e:
        logger.error(f'Error deleting task: {e}')
        return jsonify({'error': 'Failed to delete task'}), 500


@bp.route('/tasks/<int:task_id>/status', methods=['PATCH'])
def update_task_status(task_id):
    """Update only the status of a task."""

    if not request.json or 'status' not in request.json:
        return jsonify({'error': 'Status is required'}), 400

    try:
        task = TaskService.update_task(
            task_id,
            {'status': request.json['status']}
        )
        return jsonify(task.to_dict()), 200

    except ValueError as e:
        return jsonify({'error': str(e)}), 400

    except Exception as e:
        logger.error(f'Error updating task status: {e}')
        return jsonify({'error': 'Failed to update task status'}), 500