import json, hmac
from http.server import BaseHTTPRequestHandler
from .config import WEBHOOK_SECRET, CHANNEL_ID
from .common import bot, db_request, start_link, send_video

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        supplied = self.headers.get('X-Telegram-Bot-Api-Secret-Token', '')
        if not WEBHOOK_SECRET or not hmac.compare_digest(supplied, WEBHOOK_SECRET):
            return self.reply(403, {'ok':False,'error':'forbidden'})
        try:
            update = json.loads(self.rfile.read(int(self.headers.get('Content-Length','0'))))
            post = update.get('channel_post')
            if post and str(post.get('chat',{}).get('id')) == str(CHANNEL_ID):
                msg_id = str(post['message_id'])
                video = post.get('video')
                doc = post.get('document')
                media = video or (doc if doc and (doc.get('mime_type') or '').startswith('video/') else None)
                if media:
                    item = {'message_id':msg_id,'file_id':media['file_id'],'file_unique_id':media.get('file_unique_id',''),
                            'type':'video' if video else 'document','file_name':media.get('file_name',''),
                            'file_size':media.get('file_size',0),'caption':post.get('caption',''),
                            'date':post.get('date',0),'views':0,'created_at':post.get('date',0),'link':start_link(msg_id)}
                    db_request(f'videos/{msg_id}', item)
                    bot('sendMessage', {'chat_id':CHANNEL_ID,'reply_to_message_id':int(msg_id),
                         'text':'🎬 ভিডিও লিংক তৈরি হয়েছে:\n'+item['link'], 'disable_web_page_preview':True})
            message = update.get('message')
            if message and message.get('chat',{}).get('type') == 'private':
                text = message.get('text','')
                if text.startswith('/start'):
                    parts = text.split(maxsplit=1)
                    payload = parts[1].strip() if len(parts)>1 else ''
                    if payload:
                        item = db_request(f'videos/{payload}')
                        if item and item.get('file_id'):
                            send_video(message['chat']['id'], item)
                            db_request(f'videos/{payload}/views', (item.get('views',0) or 0)+1)
                            uid = str(message['from']['id'])
                            db_request(f'users/{uid}', {'id':uid,'first_name':message['from'].get('first_name',''),
                                'username':message['from'].get('username',''),'last_seen':message.get('date',0)}, 'PATCH')
                        else:
                            bot('sendMessage', {'chat_id':message['chat']['id'],'text':'দুঃখিত, ভিডিওটি পাওয়া যায়নি বা মুছে ফেলা হয়েছে।'})
                    else:
                        bot('sendMessage', {'chat_id':message['chat']['id'],'text':'স্বাগতম! চ্যানেলের ভিডিও লিংক থেকে এখানে আসুন।'})
            self.reply(200, {'ok':True})
        except Exception as e:
            self.reply(200, {'ok':False,'error':str(e)[:300]})

    def reply(self, status, data):
        raw = json.dumps(data).encode()
        self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(raw))); self.end_headers(); self.wfile.write(raw)
