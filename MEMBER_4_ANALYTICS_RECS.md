# MEMBER 4 — STUDY ENGINE, ANALYTICS & RECOMMENDATION GUIDE

> **ROLE**: Analytics & AI Recommendation Developer  
> **GIT BRANCH**: `feature/member-4-analytics`  
> **TECH STACK**: Python 3, Flask Blueprint, In-Memory Attempt Datastore, Dynamic Math Analytics, Rule-based Explainable AI Generator  
> **PRIMARY FILES TO CREATE/EDIT**:
> - `backend/services/analytics_engine.py`
> - `backend/routes/study.py`

---

## 1. TECH STACK & SYSTEM DEPENDENCIES

| Technology | Purpose | Notes |
| :--- | :--- | :--- |
| **Python 3.x** | Core backend language | Mathematical calculations & list aggregation |
| **Flask Blueprint** | Modular routing | Exposes `study_bp` registered in `app.py` |
| **Explainable AI Engine**| Recommendation formatting | Generates human-readable context ("Why" & "Suggested Action") |

---

## 2. GITHUB REPOSITORY & BRANCH WORKFLOW

> **CRITICAL RULE**: Do NOT push directly to `main`. Create your separate feature branch FIRST, do all your work on your branch, and push ONLY to your feature branch (`feature/member-4-analytics`). All feature branches will be merged into `main` at the end when everyone finishes.

* **GitHub Repository URL**: `https://github.com/ShivamJoshi7906/TCS-Hackathon`
* **Your Feature Branch**: `feature/member-4-analytics`

```bash
# Step 1: Clone or pull the repository
git clone https://github.com/ShivamJoshi7906/TCS-Hackathon.git
cd TCS-Hackathon
git checkout main
git pull origin main

# Step 2: Create and switch to your SEPARATE feature branch FIRST
git checkout -b feature/member-4-analytics

# Step 3: Write your files (backend/services/analytics_engine.py & backend/routes/study.py)

# Step 4: Commit and Push ONLY to your separate feature branch
git add .
git commit -m "Add Member 4 Analytics engine and Explainable AI recommendations"
git push origin feature/member-4-analytics
```

---

## 3. FULL SYSTEM API CONTRACT MATRIX (ZERO-CONFLICT SPECIFICATION)

To ensure zero integration issues when combining code with Members 1, 2, 3, and 5, adhere strictly to these endpoint specifications:

| Endpoint | Method | Owner | Request Payload | Response Payload |
| :--- | :--- | :--- | :--- | :--- |
| **`/api/study/attempt`** | `POST` | **Member 4** | `{"flashcard_id": 1, "is_correct": true, "topic": "Deadlocks"}` | `{"success": true, "total_studied": 8, "current_accuracy": 75.0}` |
| **`/api/analytics`** | `GET` | **Member 4** | None | `{"overall": {...}, "topic_performance": [...], "recommendation": {...}}` |
| `/api/generate` | `POST` | Member 1 | `{"text": "...", "card_count": 10}` | `{"success": true, "flashcards": [...]}` |
| `/api/upload` | `POST` | Member 2 | `multipart/form-data` | `{"success": true, "extracted_text": "..."}` |
| `/api/sample-materials`|`GET` | Member 2 | None | `{"success": true, "sample_text": "..."}` |
| `/api/report/view` | `GET` | Member 5 | None | HTML Printable Report Page |

---

## 4. YOUR ENDPOINTS IN DETAIL

### Endpoint 1: `POST /api/study/attempt`
* **Request Format**:
```json
{
  "flashcard_id": 1,
  "is_correct": true,
  "topic": "Deadlocks"
}
```
* **Response Format**:
```json
{
  "success": true,
  "total_studied": 8,
  "current_accuracy": 75.0
}
```

### Endpoint 2: `GET /api/analytics`
* **Response Format**:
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

## 5. CODE BLUEPRINT (COPY & PASTE READY)

### File 1: `backend/services/analytics_engine.py`

```python
class AnalyticsEngine:
    # In-memory attempts store for high-speed tracking
    attempts_history = []

    @classmethod
    def record_attempt(cls, card_id: int, is_correct: bool, topic: str = "General"):
        cls.attempts_history.append({
            "card_id": card_id,
            "is_correct": is_correct,
            "topic": topic
        })
        return cls.get_analytics()

    @classmethod
    def get_analytics(cls):
        total_studied = len(cls.attempts_history)
        if total_studied == 0:
            return {
                "overall": {
                    "total_cards": 10,
                    "cards_studied": 0,
                    "correct_count": 0,
                    "incorrect_count": 0,
                    "accuracy": 0.0
                },
                "topic_performance": [],
                "recommendation": {
                    "weak_topic": "None",
                    "accuracy": 0.0,
                    "overall_accuracy": 0.0,
                    "reason": "Start studying flashcards to receive personalized AI recommendations.",
                    "suggested_action": "Click 'Got It Right' or 'Needs Review' on flashcards."
                }
            }

        correct_count = sum(1 for a in cls.attempts_history if a["is_correct"])
        incorrect_count = total_studied - correct_count
        overall_acc = round((correct_count / total_studied) * 100, 1)

        # Topic Breakdown
        topic_stats = {}
        for a in cls.attempts_history:
            t = a.get("topic", "General")
            if t not in topic_stats:
                topic_stats[t] = {"correct": 0, "total": 0}
            topic_stats[t]["total"] += 1
            if a["is_correct"]:
                topic_stats[t]["correct"] += 1

        topic_performance = []
        weakest_topic = None
        lowest_acc = 101.0

        for topic_name, stats in topic_stats.items():
            acc = round((stats["correct"] / stats["total"]) * 100, 1)
            topic_performance.append({
                "topic": topic_name,
                "accuracy": acc,
                "total": stats["total"],
                "correct": stats["correct"]
            })
            if acc < lowest_acc:
                lowest_acc = acc
                weakest_topic = topic_name

        reason = f"Your accuracy in '{weakest_topic}' is {lowest_acc}%, which is below your overall average of {overall_acc}%."
        suggested_action = f"Focus on revising {weakest_topic} by practicing 5 extra targeted cards."

        return {
            "overall": {
                "total_cards": 10,
                "cards_studied": total_studied,
                "correct_count": correct_count,
                "incorrect_count": incorrect_count,
                "accuracy": overall_acc
            },
            "topic_performance": topic_performance,
            "recommendation": {
                "weak_topic": weakest_topic or "General",
                "accuracy": lowest_acc,
                "overall_accuracy": overall_acc,
                "reason": reason,
                "suggested_action": suggested_action
            }
        }
```

---

### File 2: `backend/routes/study.py`

```python
from flask import Blueprint, request, jsonify
from backend.services.analytics_engine import AnalyticsEngine

study_bp = Blueprint("study", __name__)

@study_bp.route("/api/study/attempt", methods=["POST"])
def record_study_attempt():
    data = request.json or {}
    card_id = data.get("flashcard_id", 1)
    is_correct = bool(data.get("is_correct", False))
    topic = data.get("topic", "General")

    analytics = AnalyticsEngine.record_attempt(card_id, is_correct, topic)
    return jsonify({
        "success": True,
        "total_studied": analytics["overall"]["cards_studied"],
        "current_accuracy": analytics["overall"]["accuracy"]
    })

@study_bp.route("/api/analytics", methods=["GET"])
def get_analytics():
    return jsonify(AnalyticsEngine.get_analytics())
```

---

## 6. INTEGRATION CHECKLIST

Before pushing your branch to GitHub, make sure:
- [ ] You created your branch: `git checkout -b feature/member-4-analytics`
- [ ] File paths match: `backend/services/analytics_engine.py` and `backend/routes/study.py`
- [ ] `study_bp` variable name is exported in `backend/routes/study.py`
- [ ] Tested endpoint with `py -c "import requests; print(requests.get('http://localhost:5000/api/analytics').json())"`
- [ ] Pushed ONLY to your branch: `git push origin feature/member-4-analytics`
