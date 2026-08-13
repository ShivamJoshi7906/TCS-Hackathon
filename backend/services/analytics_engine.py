import sqlite3
from backend.database import DB_PATH  # type: ignore # pyrefly: ignore

class AnalyticsEngine:
    # In-memory attempt tracker for high-speed calculation
    attempts_history = []

    @classmethod
    def record_attempt(cls, card_id: int, is_correct: bool, topic: str = "General"):
        attempt = {
            "card_id": card_id,
            "is_correct": is_correct,
            "topic": topic or "General"
        }
        cls.attempts_history.append(attempt)
        
        # Persist to SQLite
        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO attempts (flashcard_id, is_correct, topic) VALUES (?, ?, ?)",
                (card_id, 1 if is_correct else 0, topic or "General")
            )
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"SQLite attempt log fallback: {e}")
            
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
            t = a.get("topic", "General") or "General"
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

        # Formulate Explainable AI Recommendation
        reason = f"Your accuracy in '{weakest_topic}' is {lowest_acc}%, which is lower than your overall average of {overall_acc}%."
        suggested_action = f"Focus on revising {weakest_topic} by practicing 5 extra targeted cards."

        return {
            "overall": {
                "total_cards": max(10, total_studied),
                "cards_studied": total_studied,
                "correct_count": correct_count,
                "incorrect_count": incorrect_count,
                "accuracy": overall_acc
            },
            "topic_performance": topic_performance,
            "recommendation": {
                "weak_topic": weakest_topic or "General",
                "accuracy": lowest_acc if lowest_acc <= 100.0 else overall_acc,
                "overall_accuracy": overall_acc,
                "reason": reason,
                "suggested_action": suggested_action
            }
        }
