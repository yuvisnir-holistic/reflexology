# בונה את קובצי החיפוש המשותפים: ask-body-map.json ו־ask-reflexology.json.
# מריצים אחרי שינוי בתוכן של body-map.html, reflexology.html או exercises.js:  python3 make-ask-index.py
import json, http.server, threading, functools, os
from playwright.sync_api import sync_playwright
here = os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=here)); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(); c.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    for n in ('body-map', 'reflexology'):
        g = c.new_page(); g.goto(f'http://127.0.0.1:{srv.server_port}/{n}.html'); g.wait_for_timeout(1500)
        l = g.evaluate("ASK.items().map(i=>{const c=s=>String(s||'').replace(/\\s+/g,' ').trim();return i.key?[c(i.t),c(i.k),c(i.x),i.key]:[c(i.t),c(i.k),c(i.x)]}).filter(i=>i[0])")
        json.dump(l, open(os.path.join(here, f'ask-{n}.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(n, len(l))
    b.close()
