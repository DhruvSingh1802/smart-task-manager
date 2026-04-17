"""Category routes - API endpoints for category management."""
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from app import db
from app.models import Category
from app.schemas import CategorySchema, CategoryCreateSchema
import logging

logger = logging.getLogger(__name__)
bp = Blueprint('categories', __name__)

category_schema = CategorySchema()
categories_schema = CategorySchema(many=True)
category_create_schema = CategoryCreateSchema()


@bp.route('/categories', methods=['GET'])
def get_categories():
    """Get all categories.
    
    Returns:
        JSON list of categories
    """
    try:
        categories = Category.query.order_by(Category.name).all()
        return jsonify(categories_schema.dump(categories)), 200
    except Exception as e:
        logger.error(f'Error fetching categories: {e}')
        return jsonify({'error': 'Failed to fetch categories'}), 500


@bp.route('/categories', methods=['POST'])
def create_category():
    """Create a new category.
    
    Request Body:
        name (str): Category name (required, unique)
        color (str): Hex color code (optional)
    
    Returns:
        JSON representation of created category
    """
    try:
        # Validate input
        data = category_create_schema.load(request.json)
    except ValidationError as e:
        return jsonify({'error': 'Validation failed', 'details': e.messages}), 400
    
    # Check if category name already exists
    existing = Category.query.filter_by(name=data['name']).first()
    if existing:
        return jsonify({'error': f"Category '{data['name']}' already exists"}), 409
    
    # Create category
    category = Category(**data)
    
    try:
        db.session.add(category)
        db.session.commit()
        logger.info(f'Created category: {category.name}')
        return jsonify(category_schema.dump(category)), 201
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error creating category: {e}')
        return jsonify({'error': 'Failed to create category'}), 500


@bp.route('/categories/<int:category_id>', methods=['GET'])
def get_category(category_id):
    """Get a specific category by ID.
    
    Args:
        category_id: Category ID
    
    Returns:
        JSON representation of category
    """
    category = Category.query.get(category_id)
    if not category:
        return jsonify({'error': 'Category not found'}), 404
    
    return jsonify(category_schema.dump(category)), 200


@bp.route('/categories/<int:category_id>', methods=['DELETE'])
def delete_category(category_id):
    """Delete a category.
    
    Note: This will set category_id to NULL for all associated tasks.
    
    Args:
        category_id: Category ID
    
    Returns:
        Success message
    """
    category = Category.query.get(category_id)
    if not category:
        return jsonify({'error': 'Category not found'}), 404
    
    try:
        db.session.delete(category)
        db.session.commit()
        logger.info(f'Deleted category: {category_id}')
        return jsonify({'message': 'Category deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error deleting category: {e}')
        return jsonify({'error': 'Failed to delete category'}), 500