from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

def create_app():
    """Create and configure the Flask application"""
    load_dotenv()
    
    app = Flask(__name__)
    CORS(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register routes
    from routes import register_routes
    register_routes(app)
    
    return app

def register_error_handlers(app):
    """Register error handlers"""
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({"error": "Internal server error"}), 500

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Not found"}), 404
