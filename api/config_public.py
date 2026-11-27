import json
from http.server import BaseHTTPRequestHandler
from .config import FIREBASE_CONFIG
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        raw=json.dumps(FIREBASE_CONFIG).encode(); self.send_response(200)
        self.send_header('Content-Type','application/json'); self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(raw))); self.end_headers(); self.wfile.write(raw)
