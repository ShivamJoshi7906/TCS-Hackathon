from flask import Blueprint, request, jsonify  # type: ignore # pyrefly: ignore
from backend.services.doc_processor import DocumentProcessor  # type: ignore # pyrefly: ignore
import os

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
