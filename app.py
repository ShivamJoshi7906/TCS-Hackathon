from flask import Flask  # type: ignore
from backend.routes.upload import upload_bp  # type: ignore

app = Flask(__name__)
app.register_blueprint(upload_bp)

@app.route("/")
def index():
    return {"message": "TCS Member 2 Document Processor Service API"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
