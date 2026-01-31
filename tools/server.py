import http.server
import socketserver
import json
import urllib.request
import urllib.error
import os

PORT = 8000
SKILL_PATH = r"..\.agent\skills\converting-selenium-to-playwright\SKILL.md"
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "codellama:latest" # Fallback if specific model fails?

class RequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/api/convert':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                # 1. Parse Input
                user_req = json.loads(post_data.decode('utf-8'))
                selenium_code = user_req.get('seleniumCode', '')
                target_lang = user_req.get('targetLanguage', 'TypeScript')
                source_lang = user_req.get('sourceLanguage', 'Unknown')
                
                print(f"🔄 INFO: Request received to confirm conversion.")
                print(f"📝 LOG: Converting Selenium script from {source_lang} to Playwright {target_lang}")
                
                # 2. Read Skill (System Prompt)
                system_prompt = "You are a helpful assistant." # Default
                try:
                    # Resolve relative path from 'tools' dir
                    abs_skill_path = os.path.abspath(os.path.join(os.path.dirname(__file__), SKILL_PATH))
                    with open(abs_skill_path, 'r', encoding='utf-8') as f:
                        system_prompt = f.read()
                except Exception as e:
                    print(f"Error reading skill file: {e}")
                    # Continue with default or error out? Let's verify skill path in finding first.
                
                # 3. Call Ollama
                ollama_payload = {
                    "model": MODEL_NAME,
                    "system": system_prompt,
                    "prompt": f"Convert the following Selenium code to Playwright in **{target_lang}**:\n\n{selenium_code}",
                    "stream": False
                }
                
                req = urllib.request.Request(
                    OLLAMA_URL, 
                    data=json.dumps(ollama_payload).encode('utf-8'),
                    headers={'Content-Type': 'application/json'}
                )
                
                with urllib.request.urlopen(req) as response:
                   ollama_resp = json.loads(response.read().decode('utf-8'))
                   converted_code = ollama_resp.get('response', '')
                   
                   # 4. Return to Frontend
                   self.send_response(200)
                   self.send_header('Content-type', 'application/json')
                   self.end_headers()
                   response_data = {
                       "playwrightCode": converted_code,
                       "explanation": "Converted using local Ollama."
                   }
                   self.wfile.write(json.dumps(response_data).encode('utf-8'))
                   
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode('utf-8'))
        else:
            self.send_error(404)

    def do_GET(self):
        # Serve static files from current directory
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

if __name__ == "__main__":
    # Ensure we are serving from the directory containing index.html (tools/)
    # But for development simplicity, let's assume we run this from project root or tools.
    # We'll set CWD to the directory of this script.
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    with socketserver.TCPServer(("", PORT), RequestHandler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        print(f"Reading skill from: {os.path.abspath(SKILL_PATH)}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
