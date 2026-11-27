import os, json

def env(name, default=''):
    return os.environ.get(name, default).strip()

# ===== Telegram =====
BOT_TOKEN = env('BOT_TOKEN', '9090596625:AAFyN4pGoLcMcEAoCXkdxYqQQD9yE2xz1ZQ')
BOT_USERNAME = env('BOT_USERNAME', 'FX_VIDEO322_BOT').lstrip('@')
CHANNEL_ID = env('CHANNEL_ID', '-1004308342058')

WEBHOOK_SECRET = env('WEBHOOK_SECRET', 'nexa_webhook_secret_change_me_2025')
SETUP_SECRET = env('SETUP_SECRET', 'nexa_setup_secret_change_me_2025')

BASE_URL = env('VERCEL_URL')
if BASE_URL and not BASE_URL.startswith('http'):
    BASE_URL = 'https://' + BASE_URL
BASE_URL = env('APP_BASE_URL', BASE_URL)

# ===== Firebase =====
FIREBASE_CONFIG = {
    'apiKey': env('FIREBASE_API_KEY', 'AIzaSyBHqzG7JuC3cPhKXBpBJ4PcRRU_mkGhoio'),
    'authDomain': env('FIREBASE_AUTH_DOMAIN', 'bota-1aaba.firebaseapp.com'),
    'databaseURL': env('FIREBASE_DATABASE_URL', 'https://bota-1aaba-default-rtdb.firebaseio.com'),
    'projectId': env('FIREBASE_PROJECT_ID', 'bota-1aaba'),
    'storageBucket': env('FIREBASE_STORAGE_BUCKET', 'bota-1aaba.firebasestorage.app'),
    'messagingSenderId': env('FIREBASE_MESSAGING_SENDER_ID', '928998515135'),
    'appId': env('FIREBASE_APP_ID', '1:928998515135:web:fd1dcae7ffdb6e5c75410a')
}

def service_account():
    raw = env('FIREBASE_SERVICE_ACCOUNT_JSON')
    if not raw:
        return None
    try:
        return json.loads(raw)
    except Exception:
        return None
