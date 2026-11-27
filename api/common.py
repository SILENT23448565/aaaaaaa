import json, urllib.request, urllib.parse, time
from google.oauth2 import service_account
from google.auth.transport.requests import Request
from .config import BOT_TOKEN, BOT_USERNAME, CHANNEL_ID, FIREBASE_CONFIG, service_account

DB = FIREBASE_CONFIG['databaseURL'].rstrip('/')

def http_json(url, data=None, headers=None, method=None):
    body = None if data is None else json.dumps(data).encode()
    req = urllib.request.Request(url, data=body, headers=headers or {}, method=method)
    with urllib.request.urlopen(req, timeout=18) as r:
        raw = r.read().decode()
        return json.loads(raw) if raw else {}

def bot(method, data):
    if not BOT_TOKEN:
        raise RuntimeError('BOT_TOKEN is not configured')
    return http_json(f'https://api.telegram.org/bot{BOT_TOKEN}/{method}', data,
                     {'Content-Type':'application/json'})

def db_token():
    sa = service_account()
    if not sa:
        raise RuntimeError('FIREBASE_SERVICE_ACCOUNT_JSON is not configured')
    creds = service_account.Credentials.from_service_account_info(
        sa, scopes=['https://www.googleapis.com/auth/firebase.database', 'https://www.googleapis.com/auth/userinfo.email'])
    creds.refresh(Request())
    return creds.token

def db_request(path, data=None, method=None):
    token = db_token()
    url = f"{DB}/{path.strip('/')}.json?access_token={urllib.parse.quote(token)}"
    headers = {'Content-Type':'application/json'}
    return http_json(url, data, headers, method or ('PUT' if data is not None else 'GET'))

def send_video(chat_id, item):
    typ = item.get('type', 'video')
    file_id = item['file_id']
    method = 'sendDocument' if typ == 'document' else 'sendVideo'
    field = 'document' if typ == 'document' else 'video'
    return bot(method, {'chat_id': chat_id, field: file_id, 'caption': item.get('caption') or ''})

def start_link(message_id):
    return f'https://t.me/{BOT_USERNAME}?start={message_id}'
