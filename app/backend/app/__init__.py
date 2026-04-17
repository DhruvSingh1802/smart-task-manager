"""Application factory for Flask app."""
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_marshmallow import Marshmallow
import logging

# Initialize extensions
db = SQLAlchemy()
ma = Marshmallow()


def create_app(config_name='development'):
    """Create and configure Flask application.
    
    Args:
        config_name: Configuration environment (development, testing, production)
        
    Returns:
        Configured Flask application instance
    """
    app = Flask(__name__)
    
    # Load configuration
    from config import config_by_name
    app.config.from_object(config_by_name[config_name])
    
    # Initialize extensions
    db.init_app(app)
    ma.init_app(app)
    CORS(app, origins=app.config['CORS_ORIGINS'])
    
    # Setup logging
    logging.basicConfig(
        level=getattr(logging, app.config['LOG_LEVEL']),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register blueprints
    with app.app_context():
        from app.routes import tasks, categories, health
        
        app.register_blueprint(health.bp, url_prefix=app.config['API_PREFIX'])
        app.register_blueprint(tasks.bp, url_prefix=app.config['API_PREFIX'])
        app.register_blueprint(categories.bp, url_prefix=app.config['API_PREFIX'])
        
        # Create database tables
        db.create_all()
    
    return app


def register_error_handlers(app):
    """Register custom error handlers."""
    
    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({'error': 'Bad request', 'message': str(error)}), 400
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Not found', 'message': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        app.logger.error(f'Internal error: {error}')
        db.session.rollback()
        return jsonify({'error': 'Internal server error'}), 500
    
    @app.errorhandler(Exception)
    def handle_exception(error):
        app.logger.error(f'Unhandled exception: {error}', exc_info=True)
        return jsonify({'error': 'An unexpected error occurred'}), 500