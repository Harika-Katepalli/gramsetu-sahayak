"""Flask application entry point for AI-Powered Multilingual Digital Literacy Assistant."""

from flask import Flask, jsonify
from flask_cors import CORS

from config import Config
from repositories import create_repository
from routes import register_blueprints
from seed_data import WALKTHROUGHS
from services import get_ai_mode


def create_app() -> Flask:
    """Create and configure the Flask application, repository, and routes."""
    app = Flask(__name__)
    CORS(app, resources={r"/api/*": {"origins": Config.CORS_ORIGINS}})

    repo = create_repository()
    repo.init_schema()
    repo.seed_walkthroughs(WALKTHROUGHS)
    app.config["REPO"] = repo

    register_blueprints(app)

    @app.get("/api/health")
    def health_check():
        return jsonify(
            {
                "status": "ok",
                "service": "Rural Digital Literacy Assistant API",
                "db_backend": Config.DB_BACKEND,
                "ai_mode": get_ai_mode(),
            }
        )

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
