"""Health check endpoint."""
from flask import Blueprint, jsonify
from app import db
import logging

logger = logging.getLogger(__name__)
bp = Blueprint('health', __name__)


@bp.route('/', methods=['GET'])
def health_check():
    """Health check endpoint.
    
    Returns:
        JSON response with health status
    """
    return jsonify({
        'status': 'healthy',
        'message': 'Smart Task Management API',
        'version': '1.0.0'
    })


@bp.route('/health', methods=['GET'])
def detailed_health():
    """Detailed health check including database connectivity.
    
    Returns:
        JSON response with detailed health information
    """
    health_status = {
        'api': 'healthy',
        'database': 'unknown'
    }
    
    # Check database connection
    try:
        db.session.execute(db.text('SELECT 1'))
        health_status['database'] = 'healthy'
    except Exception as e:
        logger.error(f'Database health check failed: {e}')
        health_status['database'] = 'unhealthy'
        return jsonify(health_status), 503
    
    return jsonify(health_status), 200