from flask import Blueprint, request, jsonify  # type: ignore # pyrefly: ignore
from backend.services.ollama_service import OllamaService  # type: ignore # pyrefly: ignore

generate_bp = Blueprint("generate", __name__)

@generate_bp.route("/api/generate", methods=["POST"])
def generate():
    data = request.json or {}
    text = data.get("text", "")
    card_count = int(data.get("card_count", 10))
    topic_hint = data.get("topic_hint", "General")
    
    if not text or len(text.strip()) == 0:
        result = OllamaService.generate_flashcards("", card_count, topic_hint)
        return jsonify(result)
        
    result = OllamaService.generate_flashcards(text, card_count, topic_hint)
    return jsonify(result)

@generate_bp.route("/api/ollama/status", methods=["GET"])
def ollama_status():
    available = OllamaService.is_available()
    return jsonify({"ollama_available": available, "active_model": "llama-3.2-3b-it"})
