from flask import Blueprint, request, jsonify
from backend.services.ollama_service import OllamaService

generate_bp = Blueprint("generate", __name__)

@generate_bp.route("/api/generate", methods=["POST"])
def generate():
    """
    Generates flashcards from study text using Ollama SLM / Fallback.
    Payload format:
    {
      "text": "Study material text...",
      "card_count": 10,
      "topic_hint": "Operating Systems"
    }
    """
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
    """
    Checks status of local Ollama SLM engine.
    """
    available = OllamaService.is_available()
    active_model = OllamaService.get_active_model()
    return jsonify({
        "ollama_available": available,
        "active_model": active_model
    })
