from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse
import json
import os

# Path to a dummy MP3 file
DUMMY_MP3 = "example.mp3"

# Expected API key
EXPECTED_API_KEY = "NevronixAI"

class TTSHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        # --- 1️⃣ Print all headers ---
        print("=== Incoming Headers ===")
        for header, value in self.headers.items():
            print(f"{header}: {value}")
        print("========================\n")

        # --- 2️⃣ Check API Key from Authorization header ---
        auth_header = self.headers.get('Authorization', '')
        api_key = ''
        if auth_header.startswith("Bearer "):
            api_key = auth_header.split(" ", 1)[1]  # Extract token after "Bearer "

        if api_key != EXPECTED_API_KEY:
            self.send_response(401)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Invalid API Key"}).encode())
            print("Rejected request: invalid API key\n")
            return

        # --- 3️⃣ Read body ---
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        # --- 4️⃣ Parse form-urlencoded or JSON ---
        content_type = self.headers.get('Content-Type', '')
        if 'application/x-www-form-urlencoded' in content_type:
            post_data = urllib.parse.parse_qs(body.decode())
            text = post_data.get('text', [''])[0]
            voice = post_data.get('voice', [''])[0]
            language = post_data.get('language', [''])[0]
            format_ = post_data.get('format', [''])[0]
        else:
            post_data = json.loads(body)
            text = post_data.get('text', '')
            voice = post_data.get('voice', '')
            language = post_data.get('language', '')
            format_ = post_data.get('format', '')

        print(f"Received TTS request: text='{text}', voice='{voice}', language='{language}', format='{format_}'\n")

        # --- 5️⃣ Respond with dummy MP3 ---
        if os.path.exists(DUMMY_MP3):
            with open(DUMMY_MP3, 'rb') as f:
                mp3_data = f.read()

            self.send_response(200)
            self.send_header("Content-Type", "audio/mpeg")
            self.send_header("Content-Length", str(len(mp3_data)))
            self.end_headers()
            self.wfile.write(mp3_data)
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Dummy MP3 not found")

def run(server_class=HTTPServer, handler_class=TTSHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f"TTS Mock server running on port {port}...")
    httpd.serve_forever()

if __name__ == "__main__":
    run()
