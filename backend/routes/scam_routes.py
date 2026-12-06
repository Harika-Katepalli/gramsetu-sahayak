"""REST routes for the Cyber Fraud & Scam Detector."""

from flask import Blueprint, current_app, jsonify, request

from seed_data import SCAM_SAMPLES
from services import analyze_scam_message

scam_bp = Blueprint("scam", __name__)


@scam_bp.get("/scam-samples")
def get_scam_samples():
    lang = request.args.get("lang", "en").lower()
    if lang not in SCAM_SAMPLES:
        lang = "en"
    return jsonify({"language": lang, "samples": SCAM_SAMPLES[lang]})


@scam_bp.post("/scam-check")
def check_scam():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    language = (data.get("language") or "en").lower()
    session_id = (data.get("session_id") or "default-user").strip()

    if not message:
        return jsonify({"error": "Please paste a message or select a sample case to check."}), 400

    result = analyze_scam_message(message, language)
    repo = current_app.config["REPO"]
    repo.save_scam_check(session_id, result["language"], message, result["risk_level"])
    result["summary"] = repo.get_progress_summary(session_id)
    return jsonify(result)
