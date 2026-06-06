import subprocess
import time
import os
import sys

def print_colored(text, color=""):
    print(f"{text}")

print("\n" + "="*50)
print("🚀 STARTING AI LEARNING PATH AGENT")
print("="*50 + "\n")

# Start backend
print("📡 Starting Backend Server...")
backend = subprocess.Popen(
    ["uvicorn", "app.main:app", "--reload", "--port", "8000"],
    cwd=os.path.join(os.path.dirname(__file__), "backend")
)

# Wait for backend
time.sleep(3)

# Start frontend
print("🎨 Starting Frontend Interface...")
frontend = subprocess.Popen(
    ["streamlit", "run", "streamlit_app.py"],
    cwd=os.path.join(os.path.dirname(__file__), "frontend")
)

print("\n✅ BOTH SERVERS STARTED SUCCESSFULLY!")
print("📊 Backend API:  http://localhost:8000")
print("🎯 Frontend UI:   http://localhost:8501")
print("\n⚠️  Press Ctrl+C to stop both servers\n")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n🛑 Stopping servers...")
    backend.terminate()
    frontend.terminate()
    print("✅ Done!")