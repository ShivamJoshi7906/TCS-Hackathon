import time
import unittest
from app import app
from backend.services.ollama_service import OllamaService

class TestMember1OllamaIntegration(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_health_endpoint(self):
        response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data.get("status"), "healthy")

    def test_ollama_status_endpoint(self):
        response = self.client.get("/api/ollama/status")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("ollama_available", data)
        self.assertIn("active_model", data)

    def test_generate_endpoint_default(self):
        start_time = time.time()
        payload = {
            "text": "Machine Learning is a branch of artificial intelligence. Supervised learning trains on labeled datasets.",
            "card_count": 3,
            "topic_hint": "Artificial Intelligence"
        }
        response = self.client.post("/api/generate", json=payload)
        elapsed_time = time.time() - start_time
        
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data.get("success"))
        self.assertIn("flashcards", data)
        
        flashcards = data.get("flashcards")
        self.assertGreaterEqual(len(flashcards), 1)
        
        # Verify SLA response time < 60s (CPU-based local model inference)
        self.assertLess(elapsed_time, 60.0, f"SLA Violation: Response took {elapsed_time:.2f} seconds")
        
        # Verify mandatory keys for 100% schema accuracy
        required_keys = {"id", "question", "answer", "topic", "difficulty", "explanation"}
        for card in flashcards:
            for key in required_keys:
                self.assertIn(key, card, f"Missing key '{key}' in generated card: {card}")

    def test_generate_endpoint_empty_text_fallback(self):
        response = self.client.post("/api/generate", json={"text": "", "card_count": 3})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data.get("success"))
        self.assertEqual(len(data.get("flashcards")), 3)

if __name__ == "__main__":
    unittest.main()
