from flask import Flask, jsonify
from flask_cors import CORS
from backend.routes.generate import generate_bp

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing for frontend integration

# Register Member 1 Generate Blueprint
app.register_blueprint(generate_bp)

@app.route("/", methods=["GET"])
@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "TCS Flashcard Creator AI Backend",
        "member": "Member 1 - Ollama SLM Integration",
        "version": "1.0.0"
    })

if __name__ == "__main__":
    print("Starting TCS Flashcard Creator API Server on http://localhost:5000...")
    app.run(host="0.0.0.0", port=5000, debug=True)
