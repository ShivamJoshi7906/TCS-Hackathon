from flask import Flask, send_from_directory, jsonify  # type: ignore # pyrefly: ignore
from flask_cors import CORS  # type: ignore # pyrefly: ignore
from backend.database import init_db
from backend.routes.generate import generate_bp
from backend.routes.upload import upload_bp
from backend.routes.study import study_bp
from backend.routes.report import report_bp
import os

app = Flask(__name__, static_folder="static")
CORS(app)

# Initialize SQLite Database
init_db()

# Register blueprints from all members
app.register_blueprint(generate_bp)
app.register_blueprint(upload_bp)
app.register_blueprint(study_bp)
app.register_blueprint(report_bp)

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "TCS Flashcard Creator AI Backend",
        "version": "1.0.0"
    })

if __name__ == "__main__":
    print("==================================================")
    print("  TCS USE CASE 32 - AI FLASHCARD CREATOR SERVER")
    print("  Running on: http://localhost:5000")
    print("==================================================")
    app.run(host="0.0.0.0", port=5000, debug=True)
