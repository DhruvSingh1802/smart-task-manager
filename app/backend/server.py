"""ASGI wrapper for Flask app to work with uvicorn."""

from asgiref.wsgi import WsgiToAsgi
from run import app

# Convert Flask WSGI app to ASGI for uvicorn compatibility
app = WsgiToAsgi(app)