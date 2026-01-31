import urllib.request
import json
import sys

def test_ollama():
    url = "http://localhost:11434/api/generate"
    data = {
        "model": "qwen2.5-coder:latest", # Trying a common coder model, we might need to fallback
        "prompt": "Hello via Python",
        "stream": False
    }
    
    # If the user doesn't have this specific model, we can try to list models first?
    # For now, let's just check /api/tags to see what models are available.
    
    try:
        print("Checking Ollama connectivity...")
        with urllib.request.urlopen("http://localhost:11434/api/tags") as response:
            if response.status == 200:
                print("SUCCESS: Ollama is reachable.")
                models_json = json.loads(response.read().decode())
                print(f"Available models: {[m['name'] for m in models_json['models']]}")
                return True
            else:
                print(f"FAILED: Ollama returned status {response.status}")
                return False
    except urllib.error.URLError as e:
        print(f"FAILED: Could not connect to Ollama. {e}")
        print("Ensure Ollama is running (default port 11434).")
        return False
    except Exception as e:
        print(f"ERROR: {e}")
        return False

if __name__ == "__main__":
    success = test_ollama()
    sys.exit(0 if success else 1)
