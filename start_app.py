import os
import sys
import time
import subprocess
import urllib.request
import urllib.error
import shutil

OLLAMA_URL = "http://localhost:11434/api/tags"
SERVER_SCRIPT = os.path.join("tools", "server.py")

def check_ollama(quiet=False):
    try:
        with urllib.request.urlopen(OLLAMA_URL, timeout=1) as response:
            if response.status == 200:
                return True
    except:
        pass
    return False

def start_ollama():
    print("⚠️ Ollama is not running. Attempting to start...")
    
    # Check if ollama is installed
    if not shutil.which("ollama"):
        print("❌ ERROR: 'ollama' command not found in PATH.")
        print("Please install Ollama from https://ollama.com/")
        return False

    try:
        # Start ollama serve in a separate process
        # On Windows, creationflags=subprocess.CREATE_NO_WINDOW can hide it, 
        # but let's keep it simple for now or use shell=True/False depending on needs.
        # We use Popen so it runs in background relative to this script
        if os.name == 'nt':
            subprocess.Popen(["ollama", "serve"], creationflags=subprocess.CREATE_NEW_CONSOLE)
        else:
            subprocess.Popen(["ollama", "serve"])
            
        # Poll for readiness
        max_retries = 20
        for i in range(max_retries):
            print(f"   Waiting for Ollama... ({i+1}/{max_retries})")
            time.sleep(2)
            if check_ollama(quiet=True):
                print("✅ Ollama started successfully.")
                return True
        
        print("❌ ERROR: Timed out waiting for Ollama to auto-start.")
        return False
        
    except Exception as e:
        print(f"❌ ERROR: Failed to start Ollama: {e}")
        return False

def main():
    print("🚀 Starting Selenium to Playwright Converter...")
    
    # Square 1: Check connectivity
    print("Checking Ollama connectivity...")
    if not check_ollama():
        if not start_ollama():
            input("Press Enter to exit...")
            sys.exit(1)
    else:
        print("✅ Ollama is running.")

    # Square 2: Start Python Server
    if not os.path.exists(SERVER_SCRIPT):
        print(f"❌ ERROR: Server script not found at {SERVER_SCRIPT}")
        sys.exit(1)

    print("\n🌐 Starting Web Server...")
    print("👉 Open your browser to: http://localhost:8000")
    print("Press Ctrl+C to stop.\n")
    
    try:
        # Check python command
        cmd = "python"
        if shutil.which("python3"):
            cmd = "python3"
            
        subprocess.run([cmd, SERVER_SCRIPT])
    except KeyboardInterrupt:
        print("\nStopping...")

if __name__ == "__main__":
    main()
