import json
from http.server import BaseHTTPRequestHandler
from .config import BOT_TOKEN, FIREBASE_CONFIG, service_account
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        d={'ok':True,'bot_token_configured':bool(BOT_TOKEN),'firebase_database_configured':bool(FIREBASE_CONFIG['databaseURL']),
           'service_account_configured':bool(service_account())}
        b=json.dumps(d).encode(); self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
