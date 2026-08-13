from flask import Blueprint, request, jsonify  # type: ignore # pyrefly: ignore
from backend.services.analytics_engine import AnalyticsEngine  # type: ignore # pyrefly: ignore

study_bp = Blueprint("study", __name__)

@study_bp.route("/api/study/attempt", methods=["POST"])
def record_study_attempt():
    data = request.json or {}
    card_id = data.get("flashcard_id", 1)
    is_correct = bool(data.get("is_correct", False))
    topic = data.get("topic", "General")

    analytics = AnalyticsEngine.record_attempt(card_id, is_correct, topic)
    return jsonify({
        "success": True,
        "total_studied": analytics["overall"]["cards_studied"],
        "current_accuracy": analytics["overall"]["accuracy"]
    })

@study_bp.route("/api/analytics", methods=["GET"])
def get_analytics():
    return jsonify(AnalyticsEngine.get_analytics())
