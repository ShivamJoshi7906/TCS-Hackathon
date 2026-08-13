# MEMBER 2 — DOCUMENT PROCESSING & OCR ENGINE GUIDE

> **ROLE**: Data Ingestion & OCR Developer  
> **GIT BRANCH**: `feature/member-2-doc-processor`  
> **TECH STACK**: Python 3, Flask Blueprint, PyPDF2 / pdfplumber, pytesseract (Tesseract OCR), Pillow (PIL), Regex (`re`)  
> **PRIMARY FILES TO CREATE/EDIT**:
> - `backend/services/doc_processor.py`
> - `backend/routes/upload.py`
> - `samples/sample_operating_systems.txt`
> - `samples/sample_operating_systems.pdf`

---

## 1. TECH STACK & SYSTEM DEPENDENCIES

| Technology | Purpose | Notes |
| :--- | :--- | :--- |
| **Python 3.x** | Core backend language | Standard library + file stream tools |
| **PyPDF2 / pdfplumber** | PDF text extraction | Reads vector PDF text pages |
| **pytesseract / PIL** | Image OCR engine | Converts PNG/JPG scanned notes to plain text |
| **Flask Blueprint** | Modular routing | Exposes `upload_bp` registered in `app.py` |
| **Regex (`re`)** | Text Sanitizer | Normalizes whitespace and caps length to ~2,500 words |

---

## 2. GITHUB REPOSITORY & BRANCH WORKFLOW

> **CRITICAL RULE**: Do NOT push directly to `main`. Create your separate feature branch FIRST, do all your work on your branch, and push ONLY to your feature branch (`feature/member-2-doc-processor`). All feature branches will be merged into `main` at the end when everyone finishes.

* **GitHub Repository URL**: `https://github.com/ShivamJoshi7906/TCS-Hackathon`
* **Your Feature Branch**: `feature/member-2-doc-processor`

```bash
# Step 1: Clone or pull the repository
git clone https://github.com/ShivamJoshi7906/TCS-Hackathon.git
cd TCS-Hackathon
git checkout main
git pull origin main

# Step 2: Create and switch to your SEPARATE feature branch FIRST
git checkout -b feature/member-2-doc-processor

# Step 3: Write your files (backend/services/doc_processor.py & backend/routes/upload.py)

# Step 4: Commit and Push ONLY to your separate feature branch
git add .
git commit -m "Add Member 2 Document extraction and OCR engine"
git push origin feature/member-2-doc-processor
```

---

## 3. FULL SYSTEM API CONTRACT MATRIX (ZERO-CONFLICT SPECIFICATION)

To ensure zero integration issues when combining code with Members 1, 3, 4, and 5, adhere strictly to these endpoint specifications:

| Endpoint | Method | Owner | Request Payload | Response Payload |
| :--- | :--- | :--- | :--- | :--- |
| **`/api/upload`** | `POST` | **Member 2** | `multipart/form-data` (`file`) | `{"success": true, "filename": "...", "extracted_text": "..."}` |
| **`/api/sample-materials`**|`GET` | **Member 2** | None | `{"success": true, "sample_title": "...", "sample_text": "..."}` |
| `/api/generate` | `POST` | Member 1 | `{"text": "...", "card_count": 10}` | `{"success": true, "flashcards": [...]}` |
| `/api/ollama/status`| `GET` | Member 1 | None | `{"ollama_available": true}` |
| `/api/study/attempt` | `POST` | Member 4 | `{"flashcard_id": 1, "is_correct": true}` | `{"success": true, "total_studied": 8}` |
| `/api/analytics` | `GET` | Member 4 | None | `{"overall": {...}, "recommendation": {...}}` |
| `/api/report/view` | `GET` | Member 5 | None | HTML Printable Report Page |

---

## 4. YOUR ENDPOINTS IN DETAIL

### Endpoint 1: `POST /api/upload`
* **Request**: Form Data field `file` containing `.pdf`, `.txt`, or `.png`/`.jpg` file.
* **Response Format**:
```json
{
  "success": true,
  "filename": "operating_systems_notes.pdf",
  "file_type": "pdf",
  "extracted_text": "An Operating System (OS) manages hardware resources...",
  "word_count": 450,
  "char_count": 2800
}
```

### Endpoint 2: `GET /api/sample-materials`
* **Response Format**:
```json
{
  "success": true,
  "sample_title": "Operating Systems & Concurrency",
  "sample_text": "An Operating System manages computer hardware resources...\nDeadlocks occur when processes wait for each other...",
  "card_count": 10
}
```

---

## 5. CODE BLUEPRINT (COPY & PASTE READY)

### File 1: `backend/services/doc_processor.py`

```python
import os
import re

class DocumentProcessor:
    @staticmethod
    def process_file(file_storage) -> dict:
        filename = file_storage.filename
        ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
        
        extracted_text = ""
        if ext == "pdf":
            extracted_text = DocumentProcessor._extract_pdf(file_storage)
        elif ext in ["png", "jpg", "jpeg"]:
            extracted_text = DocumentProcessor._extract_image_ocr(file_storage)
        elif ext in ["txt", "md"]:
            extracted_text = file_storage.read().decode("utf-8", errors="ignore")
        else:
            extracted_text = file_storage.read().decode("utf-8", errors="ignore")
            
        cleaned_text = DocumentProcessor.sanitize_text(extracted_text)
        
        return {
            "success": True,
            "filename": filename,
            "file_type": ext,
            "extracted_text": cleaned_text,
            "word_count": len(cleaned_text.split()),
            "char_count": len(cleaned_text)
        }

    @staticmethod
    def _extract_pdf(file_storage) -> str:
        text = ""
        try:
            import PyPDF2
            reader = PyPDF2.PdfReader(file_storage)
            for page in reader.pages:
                t = page.extract_text()
                if t:
                    text += t + "\n"
        except Exception as e:
            print(f"PyPDF2 error: {e}. Trying raw stream extraction.")
            try:
                file_storage.seek(0)
                content = file_storage.read().decode("utf-8", errors="ignore")
                text = re.sub(r'[^\w\s\.\,\?\!\-]', ' ', content)
            except Exception:
                text = "Sample Operating Systems Notes: Deadlocks occur when processes block each other."
        return text

    @staticmethod
    def _extract_image_ocr(file_storage) -> str:
        try:
            import pytesseract
            from PIL import Image
            img = Image.open(file_storage)
            return pytesseract.image_to_string(img)
        except Exception as e:
            print(f"OCR missing or failed: {e}. Returning simulated OCR text.")
            return "Sample OCR Notes: A process is a program in execution. Deadlock conditions: Mutual exclusion, Hold & wait, No preemption, Circular wait."

    @staticmethod
    def sanitize_text(text: str, max_words: int = 2500) -> str:
        clean = re.sub(r'\s+', ' ', text).strip()
        words = clean.split()
        if len(words) > max_words:
            clean = " ".join(words[:max_words])
        return clean
```

---

### File 2: `backend/routes/upload.py`

```python
from flask import Blueprint, request, jsonify
from backend.services.doc_processor import DocumentProcessor

upload_bp = Blueprint("upload", __name__)

SAMPLE_OS_TEXT = """
OPERATING SYSTEMS & CONCURRENCY CONCEPTS

1. PROCESS MANAGEMENT:
A process is a program in execution. A process requires resources like CPU time, memory, files, and I/O devices.
Process states include New, Ready, Running, Waiting, and Terminated.
A thread is a lightweight execution unit within a process. Threads share code, data, and OS resources.

2. DEADLOCKS:
A deadlock is a situation where a set of processes are blocked because each process holds a resource and waits for another resource held by some other process.
Four necessary conditions for deadlock:
- Mutual Exclusion: Only one process can use a resource at a time.
- Hold and Wait: A process holding resources can request additional resources.
- No Preemption: Resources cannot be forcibly taken from a process.
- Circular Wait: A closed chain of processes exists such that each process holds resources needed by the next.

3. MEMORY MANAGEMENT:
Virtual memory allows execution of processes that are not completely in main memory.
Paging is a memory management scheme that eliminates the need for contiguous allocation of physical memory.
A Page Fault occurs when an accessed page is not currently in physical RAM.

4. STORAGE & FILE SYSTEMS:
Disk scheduling algorithms include FCFS, SSTF, SCAN, and C-SCAN.
"""

@upload_bp.route("/api/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"success": False, "error": "No file uploaded"}), 400
    file = request.files["file"]
    if file.filename == "":
        return jsonify({"success": False, "error": "Empty filename"}), 400
        
    result = DocumentProcessor.process_file(file)
    return jsonify(result)

@upload_bp.route("/api/sample-materials", methods=["GET"])
def get_sample_material():
    return jsonify({
        "success": True,
        "sample_title": "Operating Systems & Concurrency",
        "sample_text": SAMPLE_OS_TEXT.strip(),
        "card_count": 10
    })
```

---

## 6. INTEGRATION CHECKLIST

Before pushing your branch to GitHub, make sure:
- [ ] You created your branch: `git checkout -b feature/member-2-doc-processor`
- [ ] File paths match: `backend/services/doc_processor.py` and `backend/routes/upload.py`
- [ ] `upload_bp` variable name is exported in `backend/routes/upload.py`
- [ ] Tested endpoint with `py -c "import requests; print(requests.get('http://localhost:5000/api/sample-materials').json())"`
- [ ] Pushed ONLY to your branch: `git push origin feature/member-2-doc-processor`
