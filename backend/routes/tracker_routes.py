"""REST routes for Progress & Community Feedback Tracker."""

from flask import Blueprint, current_app, jsonify, request

tracker_bp = Blueprint("tracker", __name__)


@tracker_bp.get("/progress/summary")
def get_summary():
    session_id = (request.args.get("session_id") or "default-user").strip()
    repo = current_app.config["REPO"]
    return jsonify(repo.get_progress_summary(session_id))


@tracker_bp.post("/feedback")
def submit_feedback():
    data = request.get_json(silent=True) or {}
    session_id = (data.get("session_id") or "default-user").strip()
    module = (data.get("module") or "general").strip()
    rating = (data.get("rating") or "").strip().lower()
    language = (data.get("language") or "en").lower()

    if rating not in ("helpful", "not_helpful"):
        return jsonify({"error": "rating must be 'helpful' or 'not_helpful'."}), 400

    repo = current_app.config["REPO"]
    feedback_stats = repo.save_feedback(session_id, module, rating, language)
    summary = repo.get_progress_summary(session_id)
    return jsonify({**feedback_stats, "summary": summary})
