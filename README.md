# 🧠 AI Flashcard Creator & Smart Study Assistant
> **TCS Hackathon — Use Case 32**

An AI-driven educational platform that extracts study material from documents (PDF/TXT) or images (OCR), generates high-quality study flashcards using a local SLM (Ollama), and helps students practice with an interactive 3D study engine, analytics, and printable progress reports.

---

## 👥 Team Roles & Responsibilities

| Role | Responsibility | Core Files |
| :--- | :--- | :--- |
| **Member 1** | AI Backend & Ollama SLM Integration | `backend/services/ollama_service.py`<br>`backend/routes/generate.py`<br>`test_member1.py` |
| **Member 2** | Document Extraction & OCR Engine | `backend/services/doc_processor.py`<br>`backend/routes/upload.py` |
| **Member 3** | Glassmorphic UI & 3D Study Engine | `static/index.html`<br>`static/css/style.css`<br>`static/js/app.js` |
| **Member 4** | Analytics & AI Recommendations | `backend/services/analytics_engine.py`<br>`backend/routes/study.py` |
| **Member 5** | Database Logging & PDF Report Generation | `backend/database.py`<br>`backend/services/report_generator.py`<br>`backend/routes/report.py` |

---

## 🛠️ System Prerequisites

Ensure you have the following installed on your machine:
1. **Python 3.10+**
2. **Tesseract OCR** (Required for Member 2's image text extraction)
3. **Ollama** (Optional, for local AI generation)

---

## 🚀 Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/ShivamJoshi7906/TCS-Hackathon.git
   cd TCS-Hackathon
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **(Optional) Run Local AI Model:**
   * Download and run [Ollama](https://ollama.com/).
   * Pull the lightweight model:
     ```bash
     ollama pull llama3.2
     ```
   * *Note: If Ollama is offline or unavailable, the application will automatically engage the **Level 3 Fallback Engine** to generate fully featured study decks instantly.*

---

## 🏃 Running the Application

1. **Start the Flask Server:**
   ```bash
   python app.py
   ```
2. **Access the Web Interface:**
   Open your browser and navigate to:
   👉 **[http://localhost:5000](http://localhost:5000)**

---

## 🧪 Running the Tests

To verify that the AI flashcard generation service meets all schema accuracy and SLA timing constraints:

```bash
python -m unittest test_member1 -v
```

---

## 📂 Project Structure

```
TCS-Hackathon/
├── backend/
│   ├── routes/              # Blueprint endpoints for all members
│   │   ├── generate.py      # Member 1 (Ollama routes)
│   │   ├── upload.py        # Member 2 (Document upload)
│   │   ├── study.py         # Member 4 (Analytics tracking)
│   │   └── report.py        # Member 5 (PDF reports)
│   ├── services/            # Core business logic engines
│   │   ├── ollama_service.py
│   │   ├── doc_processor.py
│   │   ├── analytics_engine.py
│   │   └── report_generator.py
│   └── database.py          # Member 5 (SQLite database initialization)
├── static/                  # Member 3 (Web UI frontend assets)
│   ├── css/
│   ├── js/
│   └── index.html
├── test_member1.py          # Backend validation test suite
├── requirements.txt         # Project-wide Python dependencies
└── app.py                   # Main Flask application entry point
```
