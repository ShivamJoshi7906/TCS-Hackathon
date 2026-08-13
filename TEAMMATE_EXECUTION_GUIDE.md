# TEAMMATE EXECUTION GUIDE — TCS USE CASE 32: AI FLASHCARD CREATOR

> **STRICT HACKATHON TARGET**: 2-HOUR IMPLEMENTATION TIMELINE  
> **CORE PRINCIPLE**: WORKING DEMO > PERFECT ARCHITECTURE  
> **PIPELINE**: UPLOAD → EXTRACT → AI (OLLAMA) → FLASHCARDS → STUDY → ANALYTICS → RECOMMENDATION → REPORT

---

## 1. GITHUB COLLABORATION & BRANCH STRATEGY

> **CRITICAL RULE FOR ALL 5 MEMBERS**:  
> EVERY member MUST create their dedicated feature branch BEFORE writing any code.  
> Push ONLY to your separate feature branch while vibe coding.  
> Merging into `main` happens ONLY at the end during the final integration phase.

* **GitHub Repository**: `https://github.com/ShivamJoshi7906/TCS-Hackathon`

### Dedicated Branch Assignments
* **Member 1**: `feature/member-1-ollama`
* **Member 2**: `feature/member-2-doc-processor`
* **Member 3**: `feature/member-3-frontend`
* **Member 4**: `feature/member-4-analytics`
* **Member 5**: `main` (Main integration branch)

### Git Commands for Team Members

#### Step 1: Initial Setup (Member 5)
```bash
git init
git add .
git commit -m "initial commit: project structure and guides"
git branch -M main
git remote add origin https://github.com/ShivamJoshi7906/TCS-Hackathon.git
git push -u origin main
```

#### Step 2: Members 1 to 4 Workflow (Strictly Feature Branch Only)
```bash
# Clone repository
git clone https://github.com/ShivamJoshi7906/TCS-Hackathon.git
cd TCS-Hackathon

# Switch to main and pull
git checkout main
git pull origin main

# Create and switch to your SEPARATE feature branch (Replace N with your member number)
git checkout -b feature/member-N-name

# Do all your vibe coding, then commit and push ONLY to your feature branch:
git add .
git commit -m "Add feature module for member N"
git push origin feature/member-N-name
```

#### Step 3: Merging to Main at the End (Member 5 / Integration Lead)
```bash
git checkout main
git pull origin main
git merge origin/feature/member-1-ollama
git merge origin/feature/member-2-doc-processor
git merge origin/feature/member-3-frontend
git merge origin/feature/member-4-analytics
git push origin main
```

---

## 2. PROJECT ARCHITECTURE OVERVIEW

```text
                               ┌─────────────────────────┐
                               │   Modern Web Frontend   │
                               │ (Dashboard/Study/Report)│
                               └────────────┬────────────┘
                                            │ REST APIs / JSON
                               ┌────────────▼────────────┐
                               │    Flask Python App     │
                               └──────┬───────────┬──────┘
                                      │           │
               ┌──────────────────────▼──┐     ┌──▼──────────────────────┐
               │ Document Engine & OCR   │     │  Ollama Local SLM API   │
               │ (PDF / TXT / Tesseract) │     │ (Llama-3.2 / Gemma-3)   │
               └──────────────────────┬──┘     └──┬──────────────────────┘
                                      │           │
                                      └─────┬─────┘
                                            │ Structured Data
                               ┌────────────▼────────────┐
                               │ SQLite & Analytics Engine│
                               │  (Performance & Recs)   │
                               └────────────┬────────────┘
                                            │
                               ┌────────────▼────────────┐
                               │   Report Generator      │
                               │   (PDF / Printable)     │
                               └─────────────────────────┘
```

---

## 3. SHARED DATA CONTRACTS (API DATA FORMATS)

Every team member must strictly adhere to these JSON structures to guarantee instant 1-click integration.

### Flashcard Data Structure
```json
{
  "id": 1,
  "question": "What is a deadlock in Operating Systems?",
  "answer": "A deadlock occurs when a set of processes are blocked because each holds a resource and waits for another held by another process.",
  "topic": "Deadlocks",
  "difficulty": "Medium",
  "explanation": "Four necessary conditions: mutual exclusion, hold & wait, no preemption, circular wait."
}
```

### Analytics & Recommendation Output
```json
{
  "overall": {
    "total_cards": 10,
    "cards_studied": 8,
    "correct_count": 6,
    "incorrect_count": 2,
    "accuracy": 75.0
  },
  "topic_performance": [
    { "topic": "Processes", "accuracy": 90.0, "total": 4, "correct": 3 },
    { "topic": "Memory Management", "accuracy": 80.0, "total": 3, "correct": 2 },
    { "topic": "Deadlocks", "accuracy": 50.0, "total": 3, "correct": 1 }
  ],
  "recommendation": {
    "weak_topic": "Deadlocks",
    "accuracy": 50.0,
    "overall_accuracy": 75.0,
    "reason": "Your accuracy in Deadlocks (50%) is significantly lower than your overall average (75%).",
    "suggested_action": "Practice 5 targeted Deadlocks questions now."
  }
}
```

---

## 4. EXACT 5-MEMBER RESPONSIBILITY & WORKFLOW

---

### 👤 MEMBER 1: CORE BACKEND & OLLAMA INTEGRATION
* **Git Branch**: `feature/member-1-ollama`
* **Files**: `backend/services/ollama_service.py`, `backend/routes/generate.py`
* **Responsibilities**:
  1. Build the REST API endpoint `/api/generate` to accept extracted text.
  2. Connect to local Ollama API (`http://localhost:11434/api/generate`) using `Llama-3.2-3b-it` or `Gemma-3-4b-it`.
  3. Prompt engineering: force Ollama to output valid JSON list of flashcards.
  4. Build JSON cleaner to remove markdown block ticks (```json ... ```).
  5. **LEVEL 3 FALLBACK**: If Ollama API times out (>8s) or fails, immediately return realistic pre-generated fallback cards.

---

### 👤 MEMBER 2: DOCUMENT PROCESSING & OCR ENGINE
* **Git Branch**: `feature/member-2-doc-processor`
* **Files**: `backend/services/doc_processor.py`, `backend/routes/upload.py`, `samples/`
* **Responsibilities**:
  1. Build `/api/upload` endpoint accepting PDF, TXT, and Image (PNG/JPG).
  2. PDF: Extract clean text using PyPDF2 / pdfplumber.
  3. TXT: Read raw utf-8 text.
  4. IMAGE: Perform OCR using Tesseract / PIL (fallback to regex parsing if Tesseract missing).
  5. Text Sanitizer: Limit text length to ~3,000 words max to prevent model slowness.
  6. Create pre-loaded sample dataset (`sample_os.pdf`, `sample_os.txt`, `sample_os_notes.png`).

---

### 👤 MEMBER 3: FRONTEND UI & INTERACTIVE DASHBOARD
* **Git Branch**: `feature/member-3-frontend`
* **Files**: `static/index.html`, `static/css/style.css`, `static/js/app.js`
* **Responsibilities**:
  1. Design a premium glassmorphic dark-themed single-page app (SPA).
  2. **Screen 1**: Hero Dashboard (Stats cards: Total Cards, Cards Studied, Accuracy %, Weak Topic badge).
  3. **Screen 2**: Upload Zone with multi-step progress bar ("Extracting...", "Generating AI Cards...").
  4. **Screen 3**: 3D Flip Flashcard Study Interface with "Got it Right" (Correct) / "Needs Review" (Incorrect) controls & Keyboard shortcuts.
  5. **Screen 4**: Search & Topic filter bar.

---

### 👤 MEMBER 4: STUDY ENGINE, ANALYTICS & RECOMMENDATION ENGINE
* **Git Branch**: `feature/member-4-analytics`
* **Files**: `backend/services/analytics_engine.py`, `backend/routes/study.py`
* **Responsibilities**:
  1. Build attempt tracking API `/api/study/attempt` (records `flashcard_id` and `is_correct`).
  2. Calculate total accuracy %, cards studied vs remaining.
  3. Compute per-topic accuracy breakdown.
  4. Detect **Weakest Topic** automatically.
  5. Generate **Explainable AI Recommendation**: Clear explanation of *why* topic was flagged + actionable next steps.
  6. Provide custom practice mode endpoint (`/api/study/practice-weak-topic`).

---

### 👤 MEMBER 5: SQLITE DB, PDF REPORT GENERATOR & INTEGRATION COORDINATOR
* **Git Branch**: `main`
* **Files**: `backend/database.py`, `backend/services/report_generator.py`, `app.py`, `run_demo.py`
* **Responsibilities**:
  1. Set up lightweight SQLite schema (`flashcards`, `attempts`, `sessions`).
  2. Build HTML/Printable PDF Learning Report generator (`/api/report/view` & downloadable report).
  3. Register and wire all routes from Members 1-4 into `app.py`.
  4. Create 1-Click Demo Launcher `run_demo.py` (starts server & opens browser).
  5. Coordinate continuous integration & execute final demo dry run.

---

## 5. 2-HOUR TIMELINE BREAKDOWN

```text
[00:00 - 00:10] → Team Alignment, Git Repository Setup, JSON Contract Approval
[00:10 - 00:60] → Parallel Feature Development on Individual Git Branches
[00:60 - 00:90] → Git Merge to Main & First Integration (Upload → Extract → AI → UI)
[00:90 - 01:10] → Polish Analytics, Explainable AI Recs, Search & PDF Report
[01:10 - 01:20] → Demo Freeze, Dry-Run Verification with Sample Files
```

---

## 6. GUARANTEED DEMO FALLBACK PLAN

If local AI or OCR experiences unexpected delays during live TCS judging:
1. **Level 1 (Live AI)**: Standard mode (Ollama generates real-time SLM response).
2. **Level 2 (Pre-extracted Text)**: Bypasses file parsing directly into Ollama.
3. **Level 3 (Instant Mock Flashcards)**: If Ollama takes >8s or errors out, backend seamlessly serves cached high-quality flashcards so the UI demonstration continues without interruption.
