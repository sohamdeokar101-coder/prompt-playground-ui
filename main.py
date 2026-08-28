import subprocess
import sys
import time


def run_app():
    print("🚀 Launching FastAPI Benchmarking Engine on port 8000...")
    backend = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "src.api:app", "--port", "8000"]
    )

    time.sleep(2)

    print("🎨 Opening Streamlit Prompt Playground UI on port 8501...")
    # Fix: Changed 'src.ui.py' to 'src/ui.py'
    frontend = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "src/ui.py"]
    )

    try:
        backend.wait()
        frontend.wait()
    except KeyboardInterrupt:
        print("\nTerminating services...")
        backend.terminate()
        frontend.terminate()


if __name__ == "__main__":
    run_app()