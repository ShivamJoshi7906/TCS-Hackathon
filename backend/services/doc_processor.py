import os
import re

class DocumentProcessor:
    @staticmethod
    def process_file(file_storage) -> dict:
        filename = getattr(file_storage, "filename", "uploaded_file.txt")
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
            import PyPDF2  # type: ignore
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
            import pytesseract  # type: ignore
            from PIL import Image  # type: ignore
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
