import io
import unittest
from app import app
from backend.services.doc_processor import DocumentProcessor

class TestMember2DocProcessor(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_sanitize_text(self):
        long_text = "word " * 3000
        sanitized = DocumentProcessor.sanitize_text(long_text, max_words=2500)
        self.assertEqual(len(sanitized.split()), 2500)

    def test_get_sample_materials(self):
        response = self.app.get('/api/sample-materials')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data.get("success"))
        self.assertIn("sample_title", data)
        self.assertIn("sample_text", data)
        self.assertEqual(data.get("card_count"), 10)

    def test_post_upload_txt(self):
        file_content = b"Operating Systems: Process management and deadlocks."
        data = {
            'file': (io.BytesIO(file_content), 'os_notes.txt')
        }
        response = self.app.post('/api/upload', data=data, content_type='multipart/form-data')
        self.assertEqual(response.status_code, 200)
        res_data = response.get_json()
        self.assertTrue(res_data.get("success"))
        self.assertEqual(res_data.get("filename"), "os_notes.txt")
        self.assertEqual(res_data.get("file_type"), "txt")
        self.assertIn("Operating Systems", res_data.get("extracted_text"))

    def test_post_upload_pdf(self):
        with open('samples/sample_operating_systems.pdf', 'rb') as f:
            pdf_bytes = f.read()
        data = {
            'file': (io.BytesIO(pdf_bytes), 'sample_operating_systems.pdf')
        }
        response = self.app.post('/api/upload', data=data, content_type='multipart/form-data')
        self.assertEqual(response.status_code, 200)
        res_data = response.get_json()
        self.assertTrue(res_data.get("success"))
        self.assertEqual(res_data.get("filename"), "sample_operating_systems.pdf")
        self.assertEqual(res_data.get("file_type"), "pdf")

    def test_post_upload_no_file(self):
        response = self.app.post('/api/upload')
        self.assertEqual(response.status_code, 400)
        res_data = response.get_json()
        self.assertFalse(res_data.get("success"))

if __name__ == "__main__":
    unittest.main()
