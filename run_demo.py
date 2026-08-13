import webbrowser
import time
import subprocess
import sys

def main():
    print("==================================================")
    print("  LAUNCHING TCS USE CASE 32 - AI FLASHCARD CREATOR")
    print("==================================================")
    print("Starting Flask Backend Server...")
    
    proc = subprocess.Popen([sys.executable, "app.py"])
    time.sleep(2)
    
    print("Opening Demo Dashboard in Browser...")
    webbrowser.open("http://localhost:5000")
    
    try:
        proc.wait()
    except KeyboardInterrupt:
        proc.terminate()
        print("\nDemo server stopped.")

if __name__ == "__main__":
    main()
