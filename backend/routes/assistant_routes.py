"""REST routes for the Multilingual AI Assistant module."""

from flask import Blueprint, jsonify, request

from seed_data import STARTER_QUESTIONS
from services import ask_assistant

assistant_bp = Blueprint("assistant", __name__)


@assistant_bp.get("/assistant/starters")
def get_starters():
    lang = request.args.get("lang", "en").lower()
    if lang not in STARTER_QUESTIONS:
        lang = "en"
    return jsonify({"language": lang, "starters": STARTER_QUESTIONS[lang]})


@assistant_bp.post("/assistant/ask")
def post_ask():
    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()
    language = (data.get("language") or "en").lower()
    if not question:
        return jsonify({"error": "Please enter or speak a question first."}), 400

    result = ask_assistant(question, language)
    return jsonify(result)
