from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from .config import Config
import logging
from logging.handlers import RotatingFileHandler
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # CORS for frontend
    CORS(app, supports_credentials=True, resources={r"/api/*": {"origins": "http://localhost:3000"}})

    # JWT + limiter
    JWTManager(app)
    limiter = Limiter(key_func=get_remote_address, default_limits=["200 per day", "50 per hour"])
    limiter.init_app(app)

    # Security headers
    register_security_headers(app)
    register_error_handlers(app)

    # Logging
    if not os.path.exists("logs"):
        os.mkdir("logs")
    fh = RotatingFileHandler("logs/scenecraft.log", maxBytes=1_000_000, backupCount=5)
    fh.setLevel(logging.INFO)
    app.logger.addHandler(fh)

    from routes import register_routes
    register_routes(app)
    return app

def register_security_headers(app):
    @app.after_request
    def set_headers(resp):
        resp.headers['X-Frame-Options'] = 'DENY'
        resp.headers['X-Content-Type-Options'] = 'nosniff'
        resp.headers['Referrer-Policy'] = 'no-referrer'
        return resp
    return app

def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(e): return jsonify({"error": "not found"}), 404
    @app.errorhandler(500)
    def server_err(e): return jsonify({"error": "server error"}), 500
