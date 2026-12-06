"""REST routes for Step-by-Step Guided Walkthroughs."""

from flask import Blueprint, current_app, jsonify, request

walkthrough_bp = Blueprint("walkthroughs", __name__)


@walkthrough_bp.get("/walkthroughs")
def list_walkthroughs():
    lang = request.args.get("lang", "en").lower()
    session_id = (request.args.get("session_id") or "default-user").strip()
    repo = current_app.config["REPO"]
    items = repo.get_walkthroughs(lang, session_id)
    return jsonify({"language": lang, "walkthroughs": items})


@walkthrough_bp.post("/progress/step")
def update_step_progress():
    data = request.get_json(silent=True) or {}
    session_id = (data.get("session_id") or "default-user").strip()
    walkthrough_id = (data.get("walkthrough_id") or "").strip()
    step_number = data.get("step_number")
    completed = bool(data.get("completed", True))

    if not walkthrough_id or not isinstance(step_number, int):
        return jsonify({"error": "walkthrough_id and integer step_number are required."}), 400

    repo = current_app.config["REPO"]
    summary = repo.set_step_progress(session_id, walkthrough_id, step_number, completed)
    return jsonify({"updated": True, "summary": summary})
