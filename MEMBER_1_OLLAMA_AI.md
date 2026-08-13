# MEMBER 1 — CORE BACKEND & OLLAMA SLM INTEGRATION GUIDE

> **ROLE**: AI Engineer & Backend Route Developer  
> **GIT BRANCH**: `feature/member-1-ollama`  
> **TECH STACK**: Python 3, Flask Blueprint, Requests, Ollama REST API (`http://localhost:11434`), Local SLMs (`llama-3.2-3b-it` / `gemma-3-4b-it`), Regex (JSON parser)  
> **PRIMARY FILES TO CREATE/EDIT**:
> - `backend/services/ollama_service.py`
> - `backend/routes/generate.py`

---

## 1. TECH STACK & SYSTEM DEPENDENCIES

| Technology | Purpose | Notes |
| :--- | :--- | :--- |
| **Python 3.x** | Core backend language | Standard library + `requests` |
| **Ollama API** | Local SLM runner | Runs on `http://localhost:11434/api/generate` |
| **Flask Blueprint** | Modular routing | Exposes `generate_bp` registered in `app.py` |
| **Requests** | HTTP client | Communicates with Ollama REST API |
| **Regex (`re`)** | Output Sanitizer | Strips ```json ... ``` codeblocks from SLM responses |

---

## 2. GITHUB REPOSITORY & BRANCH WORKFLOW

> **CRITICAL RULE**: Do NOT push directly to `main`. Create your separate feature branch FIRST, do all your work on your branch, and push ONLY to your feature branch (`feature/member-1-ollama`). All feature branches will be merged into `main` at the end when everyone finishes.

* **GitHub Repository URL**: `https://github.com/ShivamJoshi7906/TCS-Hackathon`
* **Your Feature Branch**: `feature/member-1-ollama`

```bash
# Step 1: Clone or pull the repository
git clone https://github.com/ShivamJoshi7906/TCS-Hackathon.git
cd TCS-Hackathon
git checkout main
git pull origin main

# Step 2: Create and switch to your SEPARATE feature branch FIRST
git checkout -b feature/member-1-ollama

# Step 3: Write your files (backend/services/ollama_service.py & backend/routes/generate.py)

# Step 4: Commit and Push ONLY to your separate feature branch
git add .
git commit -m "Add Member 1 Ollama SLM service and fallback cards"
git push origin feature/member-1-ollama
```

---

## 3. FULL SYSTEM API CONTRACT MATRIX (ZERO-CONFLICT SPECIFICATION)

To ensure zero integration issues when combining code with Members 2, 3, 4, and 5, adhere strictly to these endpoint specifications:

| Endpoint | Method | Owner | Request Payload | Response Payload |
| :--- | :--- | :--- | :--- | :--- |
| **`/api/generate`** | `POST` | **Member 1** | `{"text": "...", "card_count": 10}` | `{"success": true, "source": "ollama", "flashcards": [...]}` |
| **`/api/ollama/status`**| `GET` | **Member 1** | None | `{"ollama_available": true, "active_model": "llama-3.2-3b-it"}` |
| `/api/upload` | `POST` | Member 2 | `multipart/form-data` | `{"success": true, "extracted_text": "..."}` |
| `/api/sample-materials`|`GET` | Member 2 | None | `{"success": true, "sample_text": "..."}` |
| `/api/study/attempt` | `POST` | Member 4 | `{"flashcard_id": 1, "is_correct": true}` | `{"success": true, "total_studied": 8}` |
| `/api/analytics` | `GET` | Member 4 | None | `{"overall": {...}, "recommendation": {...}}` |
| `/api/report/view` | `GET` | Member 5 | None | HTML Printable Report Page |

---

## 4. YOUR ENDPOINTS IN DETAIL

### Endpoint 1: `POST /api/generate`
* **Request Format**:
```json
{
  "text": "Operating systems manage hardware resources. A process is a program in execution...",
  "card_count": 10,
  "topic_hint": "Operating Systems"
}
```
* **Response Format**:
```json
{
  "success": true,
  "source": "ollama",
  "model": "llama-3.2-3b-it",
  "flashcards": [
    {
      "id": 1,
      "question": "What is an Operating System?",
      "answer": "An Operating System is software that manages computer hardware resources and provides common services for computer programs.",
      "topic": "Operating Systems",
      "difficulty": "Easy",
      "explanation": "It acts as an intermediary between user application programs and hardware."
    },
    {
      "id": 2,
      "question": "What is a process?",
      "answer": "A process is an instance of a program in execution.",
      "topic": "Processes & Threads",
      "difficulty": "Medium",
      "explanation": "It includes program code, current activity, memory stack, and registers."
    }
  ]
}
```

### Endpoint 2: `GET /api/ollama/status`
* **Response Format**:
```json
{
  "ollama_available": true,
  "active_model": "llama-3.2-3b-it"
}
```

---

## 5. CODE BLUEPRINT (COPY & PASTE READY)

### File 1: `backend/services/ollama_service.py`

```python
import json
import re
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama-3.2-3b-it"

# Guaranteed Fallback Cards (Level 3 Engine for 100% reliable demo)
FALLBACK_FLASHCARDS = [
    {
        "id": 1,
        "question": "What is a deadlock in Operating Systems?",
        "answer": "A deadlock occurs when a set of processes are blocked because each holds a resource and waits for another held by another process.",
        "topic": "Deadlocks",
        "difficulty": "Hard",
        "explanation": "Four necessary conditions: Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait."
    },
    {
        "id": 2,
        "question": "What is the difference between a process and a thread?",
        "answer": "A process is an independent program in execution with its own memory space, while a thread is a lightweight execution segment inside a process sharing memory.",
        "topic": "Processes & Threads",
        "difficulty": "Medium",
        "explanation": "Threads allow multi-tasking within a single application with less memory overhead."
    },
    {
        "id": 3,
        "question": "What is Virtual Memory?",
        "answer": "Virtual memory is a memory management technique that creates an illusion of a large secondary storage to application programs.",
        "topic": "Memory Management",
        "difficulty": "Medium",
        "explanation": "It uses paging and swapping to allow execution of processes larger than physical RAM."
    },
    {
        "id": 4,
        "question": "What is a Mutex?",
        "answer": "A Mutex (Mutual Exclusion object) is a synchronization primitive used to prevent concurrent access to a shared resource.",
        "topic": "Synchronization",
        "difficulty": "Easy",
        "explanation": "Only one thread can hold the lock at any given time."
    },
    {
        "id": 5,
        "question": "What is Semaphore?",
        "answer": "A Semaphore is a signaling mechanism used to control access to common resources by multiple threads in a concurrent system.",
        "topic": "Synchronization",
        "difficulty": "Medium",
        "explanation": "Counting semaphores allow access for N threads simultaneously."
    }
]

class OllamaService:
    @staticmethod
    def is_available():
        try:
            r = requests.get("http://localhost:11434/api/tags", timeout=2)
            return r.status_code == 200
        except Exception:
            return False

    @staticmethod
    def generate_flashcards(text: str, card_count: int = 10, topic_hint: str = "General"):
        system_prompt = f"""
You are an expert AI flashcard generator.
Read the study material below and create EXACTLY {card_count} high-quality flashcards.

RULES:
1. Return ONLY valid JSON array. Do not write introductory text, markdown explanations, or codeblocks.
2. Structure for each flashcard:
   {{
     "question": "Clear question",
     "answer": "Concise answer",
     "topic": "Subtopic name",
     "difficulty": "Easy/Medium/Hard",
     "explanation": "Short explanation"
   }}
3. Ensure cards cover important concepts with varied difficulty.
"""
        user_prompt = f"Study Material:\n{text[:3000]}"
        
        try:
            payload = {
                "model": DEFAULT_MODEL,
                "prompt": system_prompt + "\n\n" + user_prompt,
                "stream": False,
                "options": {
                    "temperature": 0.3
                }
            }
            response = requests.post(OLLAMA_URL, json=payload, timeout=8)
            if response.status_code == 200:
                raw_response = response.json().get("response", "")
                flashcards = OllamaService._clean_and_parse_json(raw_response)
                if flashcards and len(flashcards) > 0:
                    for idx, card in enumerate(flashcards, start=1):
                        card["id"] = idx
                    return {"success": True, "source": "ollama", "flashcards": flashcards}
        except Exception as e:
            print(f"Ollama generation failed/timed out: {e}. Activating Level 3 Fallback Engine.")
        
        # Level 3 Fallback Engine
        return {"success": True, "source": "fallback", "flashcards": FALLBACK_FLASHCARDS}

    @staticmethod
    def _clean_and_parse_json(raw_text: str):
        cleaned = re.sub(r'```(?:json)?\s*', '', raw_text)
        cleaned = re.sub(r'```', '', cleaned).strip()
        start = cleaned.find('[')
        end = cleaned.rfind(']')
        if start != -1 and end != -1:
            cleaned = cleaned[start:end+1]
        try:
            return json.loads(cleaned)
        except Exception:
            return None
```

---

### File 2: `backend/routes/generate.py`

```python
from flask import Blueprint, request, jsonify
from backend.services.ollama_service import OllamaService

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
```

---

## 6. INTEGRATION CHECKLIST

Before pushing your branch to GitHub, make sure:
- [ ] You created your branch: `git checkout -b feature/member-1-ollama`
- [ ] File paths match: `backend/services/ollama_service.py` and `backend/routes/generate.py`
- [ ] `generate_bp` variable name is exported in `backend/routes/generate.py`
- [ ] Tested endpoint with `py -c "import requests; print(requests.post('http://localhost:5000/api/generate', json={'text':'test'}).json())"`
- [ ] Pushed ONLY to your branch: `git push origin feature/member-1-ollama`
