"""Flask blueprint registration package."""

from flask import Flask

from .assistant_routes import assistant_bp
from .sandbox_routes import sandbox_bp
from .scam_routes import scam_bp
from .tracker_routes import tracker_bp
from .tts_routes import tts_bp
from .walkthrough_routes import walkthrough_bp


def register_blueprints(app: Flask) -> None:
    """Register all REST API blueprints under /api."""
    app.register_blueprint(assistant_bp, url_prefix="/api")
    app.register_blueprint(walkthrough_bp, url_prefix="/api")
    app.register_blueprint(sandbox_bp, url_prefix="/api")
    app.register_blueprint(scam_bp, url_prefix="/api")
    app.register_blueprint(tracker_bp, url_prefix="/api")
    app.register_blueprint(tts_bp, url_prefix="/api")
