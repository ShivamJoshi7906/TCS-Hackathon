import json
import re
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama-3.2-3b-it"

# Level 3 Fallback Flashcards Engine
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
            req = urllib.request.Request("http://localhost:11434/api/tags", method="GET")
            with urllib.request.urlopen(req, timeout=2) as resp:
                return resp.status == 200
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
            payload = json.dumps({
                "model": DEFAULT_MODEL,
                "prompt": system_prompt + "\n\n" + user_prompt,
                "stream": False,
                "options": {
                    "temperature": 0.3
                }
            }).encode("utf-8")
            
            req = urllib.request.Request(
                OLLAMA_URL,
                data=payload,
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=8) as response:
                if response.status == 200:
                    resp_data = json.loads(response.read().decode("utf-8"))
                    raw_response = resp_data.get("response", "")
                    flashcards = OllamaService._clean_and_parse_json(raw_response)
                    if flashcards and len(flashcards) > 0:
                        for idx, card in enumerate(flashcards, start=1):
                            card["id"] = idx
                        return {"success": True, "source": "ollama", "flashcards": flashcards}
        except Exception as e:
            print(f"Ollama generation fallback: {e}. Activating Level 3 Fallback Engine.")
        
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
