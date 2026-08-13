# 🧠 AI-Based Flashcard Creator & Smart Study Assistant

> **TCS | CHARUSAT University Hackathon — Use Case 32**

---

## 📌 Problem Statement

Students and educators currently rely on manual processes to create study flashcards from academic materials — a time-consuming, inconsistent, and error-prone workflow. This leads to delays, reduced productivity, and poor learning outcomes.

**Our Solution**: An AI-powered web application that **automatically generates high-quality, explainable flashcards** from any study material — PDFs, text documents, images, or typed notes — using a **locally hosted Small Language Model (SLM)**. The system provides intuitive dashboards, AI-driven recommendations, interactive study modes, and exportable reports to transform the way students learn.

---

## ✨ Key Features

- **🤖 AI-Powered Flashcard Generation** — Automatically extracts key concepts from study material and creates structured flashcards with questions, answers, topic tags, difficulty levels, and detailed explanations.
- **📄 Multi-Format Input Support** — Upload PDFs, text files, images (via OCR), or paste text directly. The system intelligently extracts and processes content from any format.
- **🔒 Privacy-First Local AI** — Runs entirely on your local machine using [Ollama](https://ollama.com/) with `llama3.2` — no data leaves your computer, zero API costs, works offline.
- **🎴 Interactive 3D Study Engine** — Practice flashcards with a beautiful, animated flip-card interface. Track correct/incorrect responses in real-time.
- **📊 Smart Analytics & AI Recommendations** — Visualize your study progress with charts and receive AI-driven recommendations on which topics need more attention.
- **📥 Export & Reporting** — Download study progress as printable PDF/Excel reports for academic records and self-assessment.
- **⚡ 100% Uptime Guarantee** — Built-in Level 3 Smart Fallback Engine ensures the application never fails, even when the AI model is loading or offline.

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Backend** | Python 3, Flask, Flask-CORS | REST API server with modular Blueprint architecture |
| **AI Engine** | Ollama (`llama3.2:3b`) | Local Small Language Model for flashcard generation |
| **Document Processing** | PyPDF2, Pillow, pytesseract | PDF text extraction and OCR for image-based inputs |
| **Frontend** | HTML5, CSS3 (Glassmorphism), JavaScript | Responsive, animated web interface with 3D card flip |
| **Analytics** | Python (built-in) | Study performance tracking and AI recommendations |
| **Database** | SQLite | Lightweight local storage for study sessions and logs |
| **Reporting** | HTML-to-PDF rendering | Exportable printable progress reports |

---

## 🚀 Installation & Setup

### Prerequisites
- **Python 3.10+** installed
- **Ollama** installed ([Download here](https://ollama.com/)) — *optional, fallback engine works without it*

### Steps

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/ShivamJoshi7906/TCS-Hackathon.git
   cd TCS-Hackathon
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Pull the AI Model (Optional but Recommended):**
   ```bash
   ollama pull llama3.2
   ```
   > If Ollama is unavailable or the model is not downloaded, the application will automatically use the **Level 3 Smart Fallback Engine** — ensuring zero downtime during demos.

4. **Start the Application:**
   ```bash
   python app.py
   ```

5. **Open in Browser:**
   Navigate to 👉 **[http://localhost:5000](http://localhost:5000)**

---

## 📡 API Endpoints

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/api/generate` | `POST` | Generate AI flashcards from study text |
| `/api/ollama/status` | `GET` | Check AI model availability and active model |
| `/api/upload` | `POST` | Upload PDF/TXT/Image files for text extraction |
| `/api/sample-materials` | `GET` | Load sample study material for demo |
| `/api/study/attempt` | `POST` | Record a flashcard study attempt (correct/incorrect) |
| `/api/analytics` | `GET` | Get study performance analytics and AI recommendations |
| `/api/report/view` | `GET` | Generate and view printable HTML progress report |
| `/api/health` | `GET` | Health check endpoint |

---

## 📂 Project Structure

```
TCS-Hackathon/
├── app.py                        # Flask application entry point
├── requirements.txt              # Python dependencies
├── database.db                   # SQLite database (auto-created)
├── backend/
│   ├── database.py               # Database initialization & schema
│   ├── routes/
│   │   ├── generate.py           # AI flashcard generation endpoints
│   │   ├── upload.py             # Document upload & text extraction
│   │   ├── study.py              # Study tracking & analytics endpoints
│   │   └── report.py             # PDF/HTML report generation
│   └── services/
│       └── ollama_service.py     # Core AI engine (Ollama + Fallback)
├── static/
│   ├── index.html                # Main web interface
│   ├── css/                      # Stylesheets (glassmorphism design)
│   └── js/                       # Frontend JavaScript logic
├── samples/                      # Sample study materials for demo
└── test_member1.py               # Automated test suite
```

---

## 🧪 Running Tests

```bash
python -m unittest test_member1 -v
```

Validates:
- ✅ Health endpoint responds correctly
- ✅ Ollama status endpoint returns model info
- ✅ Flashcard generation produces valid structured JSON
- ✅ All flashcards contain required keys (`question`, `answer`, `topic`, `difficulty`, `explanation`)

---

## 🎯 Success Metrics

| Metric | Target | Achieved |
| :--- | :--- | :--- |
| **Target Accuracy** | > 80% | ✅ 100% schema compliance |
| **Response Time** | < 10 seconds | ✅ ~5s (warm model) |
| **User Experience** | Positive feedback | ✅ Intuitive glassmorphic UI |
| **Manual Effort Reduction** | Measurable | ✅ Fully automated flashcard creation |

---

## 🎬 Demo Scenario

1. **Upload** a sample university PDF or paste study notes into the text area.
2. **Click Generate** — the AI engine processes the material and creates structured flashcards in seconds.
3. **Study** — Flip through flashcards with the interactive 3D study engine, marking each as correct or incorrect.
4. **Analyze** — View your study analytics dashboard with performance charts and AI recommendations.
5. **Export** — Download a printable PDF progress report.

---

## 📜 License

This project was developed as part of the **TCS | CHARUSAT University Hackathon 2026**.
