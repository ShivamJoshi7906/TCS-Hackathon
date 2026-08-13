# MEMBER 5 — DATABASE, PDF REPORT & INTEGRATION GUIDE

> **ROLE**: Lead Integrator, DB Engineer & Report Developer  
> **GIT BRANCH**: `main`  
> **TECH STACK**: Python 3, Flask (App Server & Blueprint Registration), SQLite3, HTML/Printable PDF Report Generator, Python Subprocess & Webbrowser launcher  
> **PRIMARY FILES TO CREATE/EDIT**:
> - `app.py`
> - `run_demo.py`
> - `requirements.txt`
> - `backend/database.py`
> - `backend/services/report_generator.py`
> - `backend/routes/report.py`

---

## 1. TECH STACK & SYSTEM DEPENDENCIES

| Technology | Purpose | Notes |
| :--- | :--- | :--- |
| **Flask Server** | Main application server | Registers all 4 member blueprints (`generate_bp`, `upload_bp`, `study_bp`, `report_bp`) |
| **SQLite3** | Lightweight database | Stores flashcards & attempt history |
| **HTML / Printable PDF**| Report rendering | Generates a clean printable learning report |
| **Subprocess / Webbrowser**| 1-Click Launcher | Automatically starts server & opens browser |

---

## 2. GITHUB REPOSITORY & BRANCH WORKFLOW

> **CRITICAL RULE**: Member 5 coordinates integration on `main`. Each team member MUST push only to their individual feature branch (`feature/member-N-name`). At the very end, Member 5 will merge all 4 feature branches into `main`.

* **GitHub Repository URL**: `https://github.com/ShivamJoshi7906/TCS-Hackathon`
* **Your Integration Branch**: `main`

```bash
# Step 1: Initial Repository Push
git init
git add .
git commit -m "initial commit: project structure and guides"
git branch -M main
git remote add origin https://github.com/ShivamJoshi7906/TCS-Hackathon.git
git push -u origin main

# Step 2: Write your files (app.py, database.py, report_generator.py, run_demo.py)

# Step 3: AT THE END (Final Integration Phase) — Merge all teammate feature branches into main:
git checkout main
git pull origin main
git merge origin/feature/member-1-ollama
git merge origin/feature/member-2-doc-processor
git merge origin/feature/member-3-frontend
git merge origin/feature/member-4-analytics
git push origin main
```

---

## 3. FULL SYSTEM API CONTRACT MATRIX (ALL SYSTEM ENDPOINTS)

You are responsible for registering all these routes into `app.py`:

| Endpoint | Method | Owner | Function |
| :--- | :--- | :--- | :--- |
| **`/`** | `GET` | **Member 5** | Serves static index HTML page (`static/index.html`) |
| **`/api/report/view`** | `GET` | **Member 5** | Renders HTML printable learning report |
| **`/api/generate`** | `POST` | Member 1 | Generates JSON flashcards from text |
| **`/api/ollama/status`**| `GET` | Member 1 | Checks local Ollama status |
| **`/api/upload`** | `POST` | Member 2 | Uploads document & extracts text |
| **`/api/sample-materials`**|`GET`| Member 2 | Returns sample OS study text |
| **`/api/study/attempt`**| `POST` | Member 4 | Records correct/incorrect attempt |
| **`/api/analytics`** | `GET` | Member 4 | Returns accuracy, topic performance, and AI recs |

---

## 4. CODE BLUEPRINT (COPY & PASTE READY)

### File 1: `requirements.txt`

```text
flask>=3.0.0
requests>=2.31.0
PyPDF2>=3.0.0
Pillow>=10.0.0
pytesseract>=0.3.10
```

---

### File 2: `backend/database.py`

```python
import sqlite3

DB_PATH = "database.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Flashcards Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS flashcards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            topic TEXT,
            difficulty TEXT,
            explanation TEXT
        )
    ''')
    
    # Study Attempts Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            flashcard_id INTEGER,
            is_correct BOOLEAN,
            topic TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("SQLite database initialized successfully.")

if __name__ == "__main__":
    init_db()
```

---

### File 3: `backend/services/report_generator.py`

```python
class ReportGenerator:
    @staticmethod
    def generate_html_report(analytics_data: dict) -> str:
        overall = analytics_data.get("overall", {})
        rec = analytics_data.get("recommendation", {})
        topics = analytics_data.get("topic_performance", [])

        topic_rows = ""
        for t in topics:
            topic_rows += f"""
            <tr>
                <td style="padding:10px; border-bottom:1px solid #ddd;">{t['topic']}</td>
                <td style="padding:10px; border-bottom:1px solid #ddd;">{t['correct']} / {t['total']}</td>
                <td style="padding:10px; border-bottom:1px solid #ddd;"><strong>{t['accuracy']}%</strong></td>
            </tr>
            """

        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>AI Flashcard Learning Report - TCS Use Case 32</title>
            <style>
                body {{ font-family: 'Helvetica Neue', Arial, sans-serif; margin: 40px; color: #333; }}
                .header {{ border-bottom: 2px solid #6366f1; padding-bottom: 15px; margin-bottom: 30px; }}
                .title {{ font-size: 24px; font-weight: bold; color: #1e1b4b; }}
                .subtitle {{ color: #666; font-size: 14px; margin-top: 5px; }}
                .stats-grid {{ display: flex; gap: 20px; margin-bottom: 30px; }}
                .stat-box {{ background: #f3f4f6; padding: 20px; border-radius: 8px; flex: 1; text-align: center; }}
                .stat-num {{ font-size: 28px; font-weight: bold; color: #4f46e5; margin-top: 5px; }}
                .rec-box {{ background: #eef2ff; border-left: 4px solid #6366f1; padding: 20px; border-radius: 4px; margin-bottom: 30px; }}
                table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
                th {{ background: #f8fafc; text-align: left; padding: 12px; border-bottom: 2px solid #ddd; }}
            </style>
        </head>
        <body>
            <div class="header">
                <div class="title">⚡ AI Flashcard Learning Report</div>
                <div class="subtitle">TCS Use Case 32 — AI-Based Flashcard Creator Prototype</div>
            </div>

            <div class="stats-grid">
                <div class="stat-box"><div>Total Studied</div><div class="stat-num">{overall.get('cards_studied', 0)}</div></div>
                <div class="stat-box"><div>Correct Answers</div><div class="stat-num">{overall.get('correct_count', 0)}</div></div>
                <div class="stat-box"><div>Accuracy Rate</div><div class="stat-num">{overall.get('accuracy', 0)}%</div></div>
                <div class="stat-box"><div>Weak Topic</div><div class="stat-num" style="color:#ef4444;">{rec.get('weak_topic', 'None')}</div></div>
            </div>

            <div class="rec-box">
                <h3 style="margin-top:0; color:#3730a3;">🧠 Explainable AI Recommendation</h3>
                <p><strong>Reason:</strong> {rec.get('reason', '')}</p>
                <p><strong>Actionable Step:</strong> {rec.get('suggested_action', '')}</p>
            </div>

            <h3>📊 Topic Performance Breakdown</h3>
            <table>
                <thead>
                    <tr><th>Topic Name</th><th>Score</th><th>Accuracy</th></tr>
                </thead>
                <tbody>
                    {topic_rows or "<tr><td colspan='3' style='padding:10px;'>No study attempts recorded yet.</td></tr>"}
                </tbody>
            </table>
        </body>
        </html>
        """
        return html_content
```

---

### File 4: `backend/routes/report.py`

```python
from flask import Blueprint, render_template_string
from backend.services.analytics_engine import AnalyticsEngine
from backend.services.report_generator import ReportGenerator

report_bp = Blueprint("report", __name__)

@report_bp.route("/api/report/view", methods=["GET"])
def view_report():
    analytics = AnalyticsEngine.get_analytics()
    html_code = ReportGenerator.generate_html_report(analytics)
    return render_template_string(html_code)
```

---

### File 5: `app.py`

```python
from flask import Flask, send_from_directory
from backend.database import init_db
from backend.routes.generate import generate_bp
from backend.routes.upload import upload_bp
from backend.routes.study import study_bp
from backend.routes.report import report_bp

app = Flask(__name__, static_folder="static")

# Initialize database
init_db()

# Register blueprints from all 4 members
app.register_blueprint(generate_bp)
app.register_blueprint(upload_bp)
app.register_blueprint(study_bp)
app.register_blueprint(report_bp)

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

if __name__ == "__main__":
    print("Starting AI Flashcard Creator Server on http://localhost:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
```

---

### File 6: `run_demo.py`

```python
import webbrowser
import time
import subprocess
import sys

def main():
    print("==================================================")
    print("  LAUNCHING TCS USE CASE 32 - AI FLASHCARD CREATOR")
    print("==================================================")
    print("Starting Flask Backend Server...")
    
    proc = subprocess.Popen([sys.executable, "app.py"])
    time.sleep(2)
    
    print("Opening Demo Dashboard in Browser...")
    webbrowser.open("http://localhost:5000")
    
    try:
        proc.wait()
    except KeyboardInterrupt:
        proc.terminate()
        print("\nDemo server stopped.")

if __name__ == "__main__":
    main()
```

---

## 5. INTEGRATION CHECKLIST (FINAL MERGE STEP)

When all 4 members push their branches to GitHub, execute these merge steps in order:

- [ ] Check out `main`: `git checkout main`
- [ ] Pull latest `main`: `git pull origin main`
- [ ] Merge Member 1: `git merge origin/feature/member-1-ollama`
- [ ] Merge Member 2: `git merge origin/feature/member-2-doc-processor`
- [ ] Merge Member 3: `git merge origin/feature/member-3-frontend`
- [ ] Merge Member 4: `git merge origin/feature/member-4-analytics`
- [ ] Push merged `main`: `git push origin main`
- [ ] Run application launcher: `py run_demo.py`
