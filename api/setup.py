import json, hmac
from http.server import BaseHTTPRequestHandler
from .config import SETUP_SECRET, WEBHOOK_SECRET, BASE_URL
from .common import bot
class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            body=json.loads(self.rfile.read(int(self.headers.get('Content-Length','0'))))
            if not SETUP_SECRET or not hmac.compare_digest(str(body.get('secret','')), SETUP_SECRET):
                return self.out(403, {'ok':False,'error':'invalid setup secret'})
            if not BASE_URL or not WEBHOOK_SECRET:
                return self.out(400, {'ok':False,'error':'APP_BASE_URL and WEBHOOK_SECRET are required'})
            result=bot('setWebhook', {'url':BASE_URL.rstrip('/')+'/api/webhook','secret_token':WEBHOOK_SECRET,
                       'allowed_updates':['message','channel_post'],'drop_pending_updates':False})
            self.out(200,result)
        except Exception as e: self.out(500,{'ok':False,'error':str(e)[:300]})
    def out(self,s,d):
        b=json.dumps(d).encode(); self.send_response(s); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
