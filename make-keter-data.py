# בונה את keter-data.js, החומר המאוחד של האתר החדש (keter.html), מתוך body-map.html ו־reflexology.html,
# ומוסיף את הספירות והשבועות המלאים מ־midot.html ו־yesodot.html, את התרגולים המלאים מאתרי הכלים, ואת keter-sefirot.json (תמצית הספירות, נערך ידנית).
# מריצים אחרי שינוי בתוכן של אחד מהם:  python3 make-keter-data.py
# התרגילים לא נכנסים לכאן: האתר טוען את exercises.js ישירות.
import json, re, os, base64, http.server, threading, functools
from bs4 import BeautifulSoup as BS
from playwright.sync_api import sync_playwright
here = os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=here)); threading.Thread(target=srv.serve_forever, daemon=True).start()
BV = ['ELEMENTS','SPECIFIC_EMOTIONS','INVASIONS','SEFIROT','SYSTEMS','PATHOLOGIES']
RV = ['ELEMENTS','SYSTEMS','PATHOLOGY_CATEGORIES','AGE_ZONES','SIGN_CATEGORIES','GALLERY_GROUPS','IMG','TOES']
def grab(b, page, names):
    g = b.new_page(); g.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    g.goto(f'http://127.0.0.1:{srv.server_port}/{page}'); g.wait_for_timeout(2500)
    d = {n: g.evaluate(f'JSON.parse(JSON.stringify({n}))') for n in names}; dom = BS(g.content(), 'html.parser'); g.close(); return d, dom
with sync_playwright() as p:
    b = p.chromium.launch(**({'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}))
    B, bd = grab(b, 'body-map.html', BV); R, rd = grab(b, 'reflexology.html', RV)
    M, _ = grab(b, 'midot.html', ['WEEKS']); Y, _ = grab(b, 'yesodot.html', ['WEEKS'])
    TD = {n: grab(b, n + '.html', [])[1] for n in ('klalei-hashkata','shvil-hapiyus','tavnit-hitbonenut','gradual-breathing-exercise','yoman-hashkata','neshama-neshima')}
    NS, _ = grab(b, 'neshama-neshima.html', ['JOURNAL_GROUPS','STAM_BOX','STAM_NAMES','SHEM_SETS','CHAPTERS','QA_GROUPS']); MD = grab(b, 'klalei-hashkata.html', ['midaData'])[0]['midaData']; b.close()
rsrc = open(os.path.join(here, 'reflexology.html'), encoding='utf-8').read(); bsrc = open(os.path.join(here, 'body-map.html'), encoding='utf-8').read()

# ---------- תמונות: יוצאות מתוך הקוד לקבצים ----------
os.makedirs(os.path.join(here, 'img/charts'), exist_ok=True); IMG = {}
for k, v in R['IMG'].items():
    m = re.match(r'data:image/(\w+);base64,(.*)', v, re.S)
    if m:
        f = f'img/charts/{k}.{m[1].replace("jpeg","jpg")}'; raw = base64.b64decode(m[2]); q = os.path.join(here, f)
        if not os.path.exists(q) or open(q, 'rb').read() != raw: open(q, 'wb').write(raw)
        IMG[k] = f
    else: IMG[k] = v

# ---------- ניקוי HTML ----------
KEEP = {'p','h3','h4','ul','ol','li','q','b','strong','br','table','thead','tbody','tr','td','th','div'}
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def link(oc):
    for r, f in ((r"jumpToElement\('(\w+)'", 'el:%s'), (r"jumpToSefirah\('([^']+)'", 'sef:%s'), (r"jumpToTool\('([\w-]+)'", 'tool:%s'), (r"bmShowEx\('([^']+)'", 'ex:%s')):
        m = re.search(r, oc or '')
        if m: return f % m[1]
def clean(e):
    out = []
    for c in e.children:
        if isinstance(c, str):
            if type(c).__name__ == 'NavigableString': out.append(esc(re.sub(r'\s+', ' ', c)))
            continue
        cls = c.get('class', []); l = link(c.get('onclick'))
        if c.name == 'svg' or 'dg-i' in cls or c.name in ('script','style'): continue
        if l: out.append(f'<a href="#{l}">{esc(c.get_text(" ", strip=True))}</a>'); continue
        if c.name == 'button': continue
        if c.name == 'figure':
            i = c.find('img'); st = c.find(class_='fert-steps'); out.append(f'<div data-chart="{i["data-key"]}"></div>'); 
            if st and st.find(['ol','p']): STEPS[i['data-key']] = ''.join(clean_one(x) for x in st.find_all(['ol','p'], recursive=False))
            continue
        if c.name == 'i' and 'rx-sw' in cls: out.append(f'<i class="sw" style="{esc(c.get("style",""))}"></i>'); continue
        if c.name in KEEP:
            k = 'boxes' if 'two-col' in cls else 'box' if 'balance-box' in cls else 'dg' if 'dg-wrap' in cls else ''
            if c.name == 'div' and not k: out.append(clean(c)); continue
            out.append(f'<{c.name}{" class="+chr(34)+k+chr(34) if k else ""}>{clean(c)}</{c.name}>')
        else: out.append(clean(c))
    return ''.join(out).strip() if e.name not in ('span',) else ''.join(out)
def clean_one(c): return f'<{c.name}>{clean(c)}</{c.name}>'
STEPS = {}

# ---------- מיזוג טקסטים ----------
W = lambda s: [x.lstrip('והבלמשכ') for x in re.findall(r'[א-ת]{2,}', s)]
S = lambda t: [s.strip() for s in re.split(r'(?<=[.?!])\s+', t or '') if s.strip() and 'חומר חלקי' not in s]
DROP = []
def new(sent, base, who=''):
    q = set(W(sent))
    if not q: return False
    for y in base:
        if len(q & set(W(y))) / len(q) >= .85:
            if who: DROP.append((who, sent)); 
            return False
    return True
FOOT = re.compile(r'רפלקסולוגיה|כף הרגל|בהונ|בוהן|חריצ|חריץ|יבלת|רצועות|קווים|קו האורך|עודף אש באזור|עובדים עלי|עובדים על |לעבוד עלי|עבודה על|באזור אדום|כאב במגע')
bo = {o['name']: o for s in B['SYSTEMS'] for o in s['organs']}
OP = {'הטחול':'הטחול','הכבד':'כבד','הקיבה':'קיבה','הלבלב':'לבלב ותריסריון','כיס המרה':'כיס המרה','המוח':'מוח','האצטרובל':'האצטרובל (בלוטת האצטרובל)','בלוטת התריס':'בלוטת התריס והפאראתריס','הטימוס':'בלוטת התימוס (עוטף הלב-תימוס)','הכליות':'כליות','שלפוחית השתן':'שלפוחית השתן','הלב':'הלב','הריאות':'ריאות','מחזור הדם':'כלי הדם','העיניים':'עיניים','האוזניים':'אוזניים','חוש הריח והאף':'אף','האשכים והפין':'אשכים וערמונית','השחלות, החצוצרות והרחם':'רחם','המחזור הנשי':'המחזור החודשי','בלוטות לימפה':'מערכת הלימפה','הוואגוס':'עצב הוואגוס','בלוטת האדרנל':'בלוטת האדרנל','מקלעת השמש (סולר פלקסוס)':'מקלעת השמש','עמוד השדרה':'עמוד השדרה','מקלעת מותני':'מקלעת מותני','עוטף הלב (פריקרד)':'עוטף הלב (פריקרד)'}
NEW = {'המעי הגס':'digestive','הסרעפת':'respiratory','השדיים':'reproductive','מערכת העצבים (כללי)':'nervous'}
ORG = {}
for s in B['SYSTEMS']:
    for o in s['organs']:
        ORG[o['name']] = dict(n=o['name'], sys=s['id'], el=o['elements'], sef=o.get('sefirah',''), func=o['func'], mean=o['meaning'], path=o.get('pathologies') or '', pl=o.get('_pl') or '', prac=o.get('practice') or '', extra=o.get('extra') or '', sides=o.get('sides') or None, refl=o['reflect'], more=[], foot=[], qa=[], alias=[])
for n, sy in NEW.items(): ORG[n] = dict(n=n, sys=sy, el=[], sef='', func='', mean='', path='', pl='', prac='', extra='', sides=None, refl='', more=[], foot=[], qa=[], alias=[])
def add(name, sents, qa=()):
    o = ORG[name]; base = [x for k in ('func','mean','path','prac','extra','pl') for x in S(o[k])]
    for s in sents:
        if not new(s, base + o['more'] + o['foot'], name): continue
        if FOOT.search(s) and s.startswith('כשהוא') and o['more']: o['foot'].append(o['more'].pop())   # המשפט נשען על זה שלפניו
        (o['foot'] if FOOT.search(s) else o['more']).append(s)
    o['qa'] += [q for q in qa if q not in o['qa']]
for s in R['SYSTEMS']:
    for o in s['organs']:
        n, t = o['name'], S(o['text']) + S(o.get('emo')); q = S(o.get('qa'))
        if n == 'המעי הדק והמעי הגס': add('מעי דק', t[:1]); add('המעי הגס', t[1:]); ORG['המעי הגס']['alias'].append(n); ORG['מעי דק']['alias'].append(n)
        elif n == 'ההיפותלמוס וההיפופיזה': 
            i = next(i for i, x in enumerate(t) if x.startswith('ההיפופיזה')); add('היפותלמוס', t[:i]); add('היפופיזה (בלוטת יותרת המוח)', t[i:]); ORG['היפותלמוס']['alias'].append(n); ORG['היפופיזה (בלוטת יותרת המוח)']['alias'].append(n)
        elif n == 'מערכת העצבים המרכזית וההיקפית (כללי)': add('מערכת העצבים (כללי)', t); ORG['מערכת העצבים (כללי)']['alias'].append(n)
        else: k = OP.get(n, n); add(k, t, q); n in ORG[k]['alias'] or ORG[k]['alias'].append(n)
# כף הרגל לאיברים שלא היה להם הסבר, נערך ב־keter-organfoot.txt
for blk in re.split(r'^@@ ', open(os.path.join(here, 'keter-organfoot.txt'), encoding='utf-8').read(), flags=re.M)[1:]:
    nm, *ls = [l.strip() for l in blk.strip().split('\n') if l.strip()]; o = ORG[nm]
    o['foot'] += [l for l in ls if l[0] != '~']; o['footx'] = [l[1:].strip() for l in ls if l[0] == '~']; o['fp'] = 1
SM = {'digest':'digestive','hormone':'endocrine','urinary':'urinary','cardio':'cardio','cardioresp':'cardio','senses':'nervous','nervous':'nervous','sexual':'reproductive','lymph':'immune','immune':'immune','emotional':'endocrine'}
SYS = [dict(id=s['id'], n=s['name'], d=s['desc'], foot=[]) for s in B['SYSTEMS']]
for s in R['SYSTEMS']:
    k = SM[s['key']]; next(x for x in SYS if x['id'] == k)['foot'].append([s['name'], s['elems'], s['intro']])

# ---------- מצבים ותופעות ----------
CP = {'עצירות':['עצירות'],'שלשולים':['מעי רגיז ושלשולים'],'בעיות עיכול כלליות (נפיחות, צרבות, גזים)':['נפיחות וגזים','צרבת וחומציות'],'כאבי גב תחתון':['כאבי גב תחתון'],'כאבי גב עליון, כתפיים וצוואר':['כאבי גב עליון וכתפיים','כאבי צוואר'],'דורבן העקב':['דורבן וכאבי כף רגל'],'פיברומיאלגיה וכאבים נודדים':['פיברומיאלגיה'],'מיגרנות וכאבי ראש':['מיגרנות וכאבי ראש'],'נדודי שינה והפרעות שינה':['קשיי שינה והפרעות שינה'],'חרדה':['אי שקט, חרדה ולחץ כרוני'],'דיכאון ותחושת דכדוך':['ירידה במצב הרוח ודכדוך'],'יתר לחץ דם':['לחץ דם גבוה'],'אסתמה וקוצר נשימה':['אסתמה וקוצר נשימה'],'תת פעילות ויתר פעילות של בלוטת התריס':['בעיות בבלוטת התריס'],'עייפות כרונית':['עייפות כרונית וחוסר חיוניות'],'קשיי פוריות':['קשיי פוריות'],'וסת לא סדירה וחוסר מחזוריות':['מחזור לא סדיר']}
by = re.search(r'var BY_ITEM=(\[\[.*?\]\]\]);', rsrc)[1]
BY = [(re.compile(m[0]), re.findall(r'[\w]+', m[1])) for m in re.findall(r'\[/(.+?)/,\[([^\]]*)\]\]', by)]
def charts(n): return next((c for r, c in BY if r.search(n)), [])
COND = []; CM = {}
for g in B['PATHOLOGIES']:
    for x in g['items']: c = dict(n=x['name'], g=g['systemName'], sys=g['systemId'], sym=x['symptoms'], phys=x['physical'], emo=x['emotional'], tools=[[t['type'], t['text']] for t in x['tools']], foot=[], ch=[]); COND.append(c); CM[c['n']] = c
GN = {'immune':('מערכת החיסון והלימפה','immune'), 'fertility':('פריון, הריון ולידה','fert'), 'kids':('ילדים','kids')}; ALIAS = {}
for g in R['PATHOLOGY_CATEGORIES']:
    for x in g['items']:
        f = dict(n=x['name'], t=x['text'], s=[z.strip(' .') for z in (x.get('signs') or '').split(';') if z.strip(' .')]); ts = CP.get(x['name'])
        if not ts:
            nm, sy = GN[g['key']]; c = dict(n=x['name'], g=nm, sys=sy, sym='', phys='', emo='', tools=[], foot=[], ch=[]); COND.append(c); CM[c['n']] = c; ts = [c['n']]
        for t in ts: CM[t]['foot'].append(f); CM[t]['ch'] += [k for k in charts(x['name']) if k not in CM[t]['ch']]
        ALIAS[x['name']] = ts[0]
ol = re.search(r'const ORGAN_LINKS = \{(.*?)\n  \};', rsrc, re.S)[1]
for m in re.finditer(r"'([^']+)':\[\[(.*?)\],\[(.*?)\],\[(.*?)\]\]", ol):
    f = lambda s: re.findall(r"'([^']+)'", s); con = list(dict.fromkeys([ALIAS[x] for x in f(m[2]) if x in ALIAS] + [x for x in f(m[4]) if x in CM]))
    for o in ORG.values():
        if m[1] in o['alias']: o['cond'] = con; o['ch'] = f(m[3])

# חומר נוסף לכל מצב, נערך ב־keter-conds.txt
for blk in re.split(r'^@@ ', open(os.path.join(here, 'keter-conds.txt'), encoding='utf-8').read(), flags=re.M)[1:]:
    nm, *ls = [l.strip() for l in blk.strip().split('\n')]; x = {}
    for l in ls:
        if not l: continue
        f, v = l.split(': ', 1)
        x.setdefault(f, []).append((lambda q: [q[0], q[1] if len(q) > 1 else ''])(v[2:].split(': ', 1)) if v.startswith('+ ') else v)
    CM[nm]['x'] = x

# ---------- יסודות ----------
EL = {}
for k in ('fire','air','water','earth'):
    e, r = B['ELEMENTS'][k], R['ELEMENTS'][k]; base = [x for f in ('essence','balanced','positive','excess','deficiency','pathologies','defense','selfBody','selfEmotion') for x in S(e[f])]
    inv = []
    for v in r['invasions']:
        bi = {'body': e['selfBody'], 'emotion': e['selfEmotion']} if v['to'] == k else B['INVASIONS'][k].get(v['to'], {})
        inv.append(dict(to=v['to'], t=v['title'], b=[bi.get('body','')] + [s for s in S(v['phys']) if new(s, [bi.get('body','')])], e=[bi.get('emotion','')] + [s for s in S(v['emo']) if new(s, [bi.get('emotion','')])], qa=v.get('qa','')))
    EL[k] = {f: e[f] for f in ('name','tagline','essence','balanced','positive','excess','deficiency','pathologies','defense','practice')} | dict(more=[s for s in S(r['psych']) if new(s, base)], inv=inv, foot=dict(loc=r['location'], phys=r['physical'], ex=r['excess'], de=r['deficit']), emo=[[x['name'], x['text']] for x in B['SPECIFIC_EMOTIONS'] if x['element'] == k])

# ---------- שיוכים שיובל קבע לאיברים שלא היו להם (23.12.2026) ----------
for n, e, s in (('המעי הגס',['earth','water'],'יסוד, תפארת'),('הסרעפת',['water','fire'],'תפארת'),('השדיים',['water'],'תפארת, חסד'),('מערכת העצבים (כללי)',['air'],'דעת')): ORG[n]['el'] = e; ORG[n]['sef'] = s
# השלמות ממסמך הסימבוליקה של מערכות הגוף (25.12.2026), בניסוח מקוצר
for n, x in {
  'מוח': 'המערכת הלימבית, בעומק המוח, אחראית על רגש, זיכרון וקבלת החלטות. היא הגשר בין מה שמודע למה שלא, ובין המחשבה לרגש.',
  'מערכת העצבים (כללי)': 'גם החומרים שמעבירים את המסרים מספרים משהו: דופמין על מוטיבציה, סרוטונין על מצב רוח ורגיעה, ונוראדרנלין על ערנות ותגובה.',
  'כלי הדם': 'לדם יש כמה מעגלים, וכל אחד מראה זרימה אחרת. המעגל בין הלב לריאות מחבר בין האהבה, שבלב, לרוח, שבנשימה.',
  'שרירי השלד (כללי)': 'סיבי השריר האיטיים מדברים על סבלנות והתמדה, גם ברגש. המהירים מדברים על תגובה מהירה, החלטה והתפרצות קצרה.'}.items(): ORG[n]['more'].append(x)
ORG['מערכת העצבים (כללי)']['more'].append('המערכת הסימפתטית, המפעילה, שייכת לנצח, והפאראסימפתטית, המאטה, להוד.')

# ---------- ספירות: אתר המידות, מפת הגוף והתמצית ----------
SX = json.load(open(os.path.join(here, 'keter-sefirot.json'), encoding='utf-8'))
flat = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
ps = lambda l: ''.join(f'<p>{esc(x)}</p>' for x in l if x)
def soft(h):   # מנקה את ה־HTML של אתרי המידות והיסודות
    return clean(BS(h, 'html.parser'))
def plus(h, extra):   # מוסיף משפטים ממפת הגוף רק אם הם לא כבר כתובים
    base = S(flat(h)); add = [s for s in S(extra or '') if new(s, base)]
    return h + ps([' '.join(add)])
def week(w): return dict(d=w['daily'], days=[[x['l'], x['lens'], x['ex'], x['do'], x['look'], x.get('q') or ''] for x in w['days']], q=w['endQ'])
MW = {w['name']: w for w in M['WEEKS'].values()}; YW = {'fire':Y['WEEKS']['esh'], 'air':Y['WEEKS']['ruach'], 'water':Y['WEEKS']['mayim'], 'earth':Y['WEEKS']['afar']}
SEFS = []
# גוני הספירות, לפי הסדר של ריבוי האור.
COL = {'כתר':('שקוף','#FFFFFF'),'חכמה':('לבן','#FFFFFF'),'בינה':('אדום ארגמן','#A3243B'),'דעת':('תכלת למעלה, סגול בעורף','#8AA6D6'),'חסד':('כחול','#3F6FB5'),'גבורה':('כתום אדום','#D2552B'),'תפארת':('ירוק, ויש האומרים ורוד עדין','#5E9A5C'),'נצח':('אפור','#9AA0A6'),'הוד':('חום','#7B5A3C'),'יסוד':('צהוב','#E3B93C'),'מלכות':('שחור','#2A2A2A')}
for s in B['SEFIROT']:
    n = s['name']; x = SX[n]; o = {k: s.get(k) for k in ('name','quality','inner','force','body','colorName','color')} | dict(el=x['el'], ln=x['line'], opp=x['opp'], ask=x['ask'], stress=x.get('stress',''))
    sec = []; w = MW.get(n)
    if w:
        g = {}
        for q in w['sections']:
            k = 'mean' if q['t'].startswith('משמעות') else 'bal' if q['t'].startswith('כש') and 'מאוזנ' in q['t'].replace('מאוזן','מאוזנ') else 'exc' if 'יותר מדי' in q['t'] else 'def' if q['t'].startswith('כשחסר') else 'body' if q['t'] == 'בגוף' else None
            if k: g[k] = soft(q['html'])
            else: sec.append([q['t'], soft(q['html'])])
        sec = [['משמעות הספירה', plus(g['mean'], s.get('note'))]] + sec[:]
        main = [['באיזון', plus(g['bal'], s.get('balanced'))], ['עודף', plus(g['exc'], s.get('excess'))], ['חוסר', plus(g['def'], s.get('deficiency'))]]
        off = [[a, ps(b)] for a, b in x['off2']]; body = g['body']; o['week'] = week(w)
    else:
        sec = [[a, ps(b)] for a, b in x['sec']]; sec[0][1] = plus(sec[0][1], s.get('note'))
        main = [['באיזון', plus(ps(x['bal']), s.get('balanced'))], ['עודף', ps(x['exc'])], ['חוסר', plus(ps(x['def']), s.get('imbalance'))]]
        off = [[a, ps(b)] for a, b in x['off']]; body = ps(x['body']); o['week'] = None
    o['sec'] = sec; o['main'] = main; o['off'] = off; o['bodyT'] = body; o['work'] = plus(ps(x.get('work') or []), s.get('practice')) if (x.get('work') or s.get('practice')) else ''
    o['tools'] = x['tools']; o['colorName'], o['color'] = COL[n]
    SEFS.append(o)
for k, w in YW.items():
    EL[k]['week'] = week(w); EL[k]['ext'] = [[q['t'], soft(q['html'])] for q in w['sections'] if q['t'] in ('המידה המתקנת','היסוד שמולו','הריאה והראייה')]

# ---------- תרגולים מלאים, מתוך אתרי הכלים ----------
def inner(e):
    o = []
    for c in e.children:
        if isinstance(c, str):
            if type(c).__name__ == 'NavigableString': o.append(esc(re.sub(r'\s+', ' ', c)))
            continue
        cl = c.get('class', [])
        if c.name in ('script','style','svg','button','input','textarea','img','select','label') or 'tap-hint' in cl: continue
        if 'g-m' in cl: o.append(inner(c) + '/'); continue
        if c.name == 'br': o.append('<br>')
        elif c.name in ('p','ul','ol','li','q','b','strong','em'): o.append(f'<{c.name}>{inner(c)}</{c.name}>')
        elif c.name in ('div','section','article','details','table','tr','td','header','figure','blockquote'):
            x = inner(c).strip()
            if x: o.append(x if re.match(r'<(p|ul|ol)', x) else f'<p>{x}</p>')
        else: o.append(inner(c))
    return ''.join(o)
def split(root, heads=('h1','h2','h3','h4','h5','summary')):
    out = [['','']]
    def walk(e):
        for c in list(e.children):
            if isinstance(c, str):
                if type(c).__name__ == 'NavigableString' and c.strip(): out[-1][1] += f'<p>{esc(c.strip())}</p>'
                continue
            if c.name in ('script','style','svg','button','input','textarea','img','select','nav','label'): continue
            if c.name in heads:
                [x.extract() for x in c.select('svg,button')]; k = c.find(class_='kicker'); kt = k.get_text(' ', strip=True) if k else ''; k and k.extract()
                t = re.sub(r'\s*[+‹›▾]\s*$', '', re.sub(r'\s+', ' ', c.get_text(' ', strip=True))); out.append([(kt + ': ' if kt else '') + t, '']); continue
            if c.find(list(heads)): walk(c); continue
            x = inner(c).strip()
            if x: out[-1][1] += f'<{c.name}>{x}</{c.name}>' if c.name in ('p','ul','ol') else x if re.match(r'<(p|ul|ol)', x) else f'<p>{x}</p>'
    walk(root); return [[t, h.replace('יהוָה','יהוָה')] for t, h in out if t or h]
def tidy(h):
    h = h.replace("יְהֹוָ'ה", 'יְהוָ׳ה').replace("יהֹוָ'ה", 'יהוָ׳ה')
    h = re.sub(r'\s*<p>\s*(?:לחץ לפתיחה|להעמקה נוספת[^<]*)\s*</p>', '', h); h = re.sub(r'(<p>[^<]*</p>)\s*\1', r'\1', h)
    h = re.sub(r'<p>((?:שלב|חלק|דרך) [א-ת]+[׳\']?)</p>\s*<p>([^<]{2,70})</p>', r'<h4>\1: \2</h4>', h)
    h = re.sub(r'<p>(להעמקה[^<]{0,40}|פסוקים? מומלצי?ם?|פסוק מומלץ|שם הוי"ה מומלץ|שלושה כלים חיצוניים|אומר/אומרת לעצמי)</p>', r'<h4>\1</h4>', h)
    h = re.sub(r'<p>(?:דרגהכוח[^<]*|שלבמה עושים[^<]*|לחיצה על [^<]*פותחת[^<]*)</p>', '', h)
    return h.replace(', לחץ לפתיחה', '').replace(' — ', ', ').replace('<br><br>', '</p><p>')
def deep(id, n, d, f, sel, by=(), drop=(), group=None, page=None):
    r = []
    for q in sel.split(','): r += split(TD[f].select_one(q))
    if group:
        z = []
        for t, h in r:
            if z and group.search(t): z[-1][1] += f'<h4>{esc(t)}</h4>{h}'
            else: z.append([t, h])
        r = z
    r = [[t, tidy(h)] for t, h in r if flat(h) and not any(t.startswith(x) for x in drop)]
    DEEP.append(dict(id=id, n=n, d=d, by=list(by), p=page or f + '.html', s=r))
DEEP = []
deep('tavnit','תבנית ההתבוננות, צעד אחר צעד','שישה שלבים: הכנעה, הבדלה והמתקה','tavnit-hitbonenut','#steps,#life',['scatter','self'])
deep('mood','השקטה לפי מצב','כעס, דאגה, עצבות, בלבול, תאווה ורצונות סוערים','klalei-hashkata','#tab-mood',['anger','worry','sad','scatter','craving'],drop=['לפי מצב'])
deep('kelim','השקטה לפי כוחות הנפש','תאוות, רוח, נשמה, רצונות וכוח המדמה','klalei-hashkata','#tab-kelim',['craving','worry','scatter'],drop=['כלי העבודה'])
deep('hit','הדומיה, שעת אמת והתבוננות הדבקות','התבוננויות מתוך כללי ההשקטה','klalei-hashkata','#tab-hit',['worry','scatter'],drop=['התבוננויות','תבנית ההתבוננות'])
deep('guide','מדריך למטפל','איך עובדים עם השיטה בקליניקה','klalei-hashkata','#tab-guide')
def pius(id, n, d, v, by):
    e = TD['shvil-hapiyus'].select_one(v); s = []; pre = []
    for c in e.select('.detail-hero-title,.detail-hero-desc,.step-card,.warn,.note,.callout,.tip-card,.info-card,.outro'):
        if 'step-card' in c.get('class', []): s.append([c.select_one('.step-num').get_text(strip=True) + ': ' + c.select_one('.step-title').get_text(strip=True), '<p>' + inner(c.select_one('.step-body')).strip() + '</p>'])
        elif not s: pre.append(f'<p>{inner(c).strip()}</p>')
    for c in e.select('.step-card,.section-head,.detail-hero'): c.extract()
    rest = split(e)
    DEEP.append(dict(id=id, n=n, d=d, by=by, p='shvil-hapiyus.html', s=[[t, tidy(h)] for t, h in ([['לפני שמתחילים', ''.join(pre)]] if pre else []) + [['חשוב לדעת', h] for t, h in rest if flat(h)][:1] + s]))
pius('pius-karov','שביל הפיוס: עם הקרובים','המסלול המלא, שלב אחר שלב','#view-karov',['relation','anger'])
pius('pius-hashem','שביל הפיוס: עם הבורא','המסלול המלא, שלב אחר שלב','#view-hashem',['anger','sad'])
pius('pius-atzmi','שביל הפיוס: עם עצמי','המסלול המלא, שלב אחר שלב','#view-atzmi',['self'])
deep('neshima','נשמה ונשימה, התרגול המלא','נשימה על פי אותיות השם, בהדרגה','neshama-neshima','#practiceView',['worry','pain'],drop=['התרגול המלא','האלף בית'])
MAJ = {'הוראות כלליות':'לפני שמתחילים: כללי התרגול','תרגול פתיחה':'','ליהנות ולהרגיש':'','ארבע שאיפות ברצף':'','שאיפה ונשיפה, ארבע':'','ארבע פעמים בכל אות':'','שלוש הטכניקות':'','מסע הנשימה':'','לפי איבר וכוח נפש':'','כיוון האוויר בתוך':'','סקירת כוחות':'','האותיות כמראה':'','תרגול הניקוד':'','תרגול האותיות הסופיות':'','עוררות כוחות':'','ראיית התגים':'','נשימה במילוי':'','שיעור קומה':'','פתיחת היום':'','ייחוד הנשימה':'','לרגע של לחץ':'נשימות קצרות לרגעים ביום'}
z = []
for t, h in DEEP[-1]['s']:
    k = next((k for k in MAJ if t.startswith(k)), None)
    if k or not z: z.append([MAJ.get(k) or t, h if len(flat(h)) > 20 else '']); 
    if k and MAJ[k] and not k.startswith('הוראות'): z[-1][1] = f'<h4>{esc(t)}</h4>{h}'
    if not k and z and z[-1][0] != t: z[-1][1] += (f'<h4>{esc(t)}</h4>' if t not in ('התבוננות','שלבי הלימוד') else '') + (h if len(flat(h)) > 20 else '')
DEEP[-1]['s'] = z
deep('gradual','תרגיל נשימה הדרגתי','ארבעת חלקי הנשימה, גרסה קצרה','gradual-breathing-exercise','main',['worry'])
deep('yoman','יומן ההשקטה','איך כותבים, בבוקר, במהלך היום ולפני השינה','yoman-hashkata','#journal',['sleep','scatter'])
deep('yomyom','ההתבוננות לאורך היום','לתרגל בשקט, ואז ברגע עצמו','yoman-hashkata','#contemplation',['anger','scatter'])

# ---------- לימוד, פסוקים, שמות ויומן, מתוך אתרי הכלים ----------
pack = lambda h: tidy(inner(BS(h, 'html.parser')))
name = lambda s: tidy(re.sub(r"(?<=[א-ת\u05b0-\u05c7])'(?=[א-ת])", '׳', s.replace("יְהֹוָ'ה", 'יְהוָ׳ה').replace("יהֹוָ'ה", 'יהוָ׳ה')))
LEARN = []
def learn(id, n, d, s, page): LEARN.append(dict(id=id, n=n, d=d, by=[], p=page, s=[[a, h] for a, h in s if flat(h)]))
def secs(f, sel, drop=()): return [[a, tidy(h)] for q in sel.split(',') for a, h in split(TD[f].select_one(q)) if not any(a.startswith(x) for x in drop)]
hv = TD['neshama-neshima'].select_one('#homeView'); [x.extract() for x in hv.select('#myPractice')]
learn('limud','נשמה ונשימה, הלימוד','מהנשימה הראשונה ועד שם הוי״ה', [[a, tidy(h)] for a, h in split(hv) if len(flat(h)) > 300][:1] + [[c['title'], pack(c['html'])] for c in NS['CHAPTERS']], 'neshama-neshima.html')
learn('sheelot','שאלות ותשובות על הנשימה','על התרגול, הגוף, הנפש, האותיות והזהירות', [[g['title'], '<div class="k-in">' + ''.join(f'<details class="k-acc"><summary><span>{esc(q["q"])}</span><i class="k-pl"></i></summary><div class="k-body">{pack(q["a"])}</div></details>' for q in g['items']) + '</div>'] for g in NS['QA_GROUPS']], 'neshama-neshima.html')
learn('tavnit-reka','תבנית ההתבוננות, הרקע','מסע הנשמה, ארבעת הכיוונים ומפת הנפש', secs('tavnit-hitbonenut','#intro,#summary',('בהצלחה','כמה מילים')), 'tavnit-hitbonenut.html')
sh = TD['shvil-hapiyus'].select_one('#view-home'); [x.extract() for x in sh.select('[onclick]')]
leaf = [e for e in sh.find_all(['p','div','h1','h2','h3','li']) if not e.find(['p','div','h1','h2','h3','li'])]
learn('pius-reka','שביל הפיוס, הרקע','למה פיוס, ושלושת שלבי ההכנעה', [['משימת הפיוס', ''.join(f'<p>{x}</p>' for x in [tidy(inner(e)).strip() for e in leaf] if len(flat(x)) > 12 and 'מַסְלוּלֵי פִּיּוּס' not in x[:40])]], 'shvil-hapiyus.html')
learn('yoman-reka','יומן ההשקטה, הרקע','למה לכתוב, ומה הקשר לגוף', secs('yoman-hashkata','#intro'), 'yoman-hashkata.html')
VERSES = [[name(c.select_one('h3').get_text(strip=True)), [[name(x.select_one('.pasuk-text').get_text(' ', strip=True)), x.select_one('.pasuk-source').get_text(strip=True)] for x in c.select('.pasuk-card')]] for c in TD['klalei-hashkata'].select('#tab-psukim .acc-card')]
st = split(TD['yoman-hashkata'].select_one('#strength')); STRONG = dict(lead=tidy(st[0][1]), g=[[a, re.findall(r'<p>(.*?)</p>', h)] for a, h in st[1:] if '<p>' in h])
STAM = [[NS['STAM_NAMES'][i], NS['STAM_BOX'][i], q['d']] for i, q in enumerate(TD['neshama-neshima'].select('#stamChart path'))]
SHEM = [dict(k=k, n=v['label'] or 'בלי ניקוד', nk=v['n'], b=name(MD[k]['body']) if k in MD else '') for k, v in NS['SHEM_SETS'].items()]
SHEMB = [[a, tidy(h)] for a, h in split(TD['klalei-hashkata'].select_one('#tab-shem')) if a.startswith('נשימת')]
YOMAN = [[g['title'], [q.replace('\\', '/') for q in g['qs']]] for g in NS['JOURNAL_GROUPS']]

# ---------- רקע, מפות כאב, מעגלי זמנים, התמחויות ----------
def cards(sel): 
    out = []
    for d in rd.select(sel): out.append([d.find(['h3','h2']).get_text(' ', strip=True), clean(d.find(class_='body'))])
    return out
BG = []
for g in bd.select('#backgroundView > .tools-group'):
    BG.append([g.find('h3').get_text(strip=True), g.find(class_='tool-lead').get_text(' ', strip=True), [[c.find('h3').get_text(strip=True), (c.find(class_='bg-sub') or c.find('h3')).get_text(' ', strip=True), clean(c.find(class_='organ-body'))] for c in g.select('.organ-body > .organ-card')]])
def sect(view):
    out = []
    for c in rd.select(f'#{view} .wrap > .card'): h = c.find('h2') or c.find('h3'); t = h.get_text(' ', strip=True); h.extract(); out.append([t, clean(c)])
    return out
PAIN = dict(lead=(rd.select_one('#view-pain .lead') or rd.select_one('#view-pain .section-head p')).get_text(' ', strip=True), how=sect('view-pain'), org=[[d.find('summary').get_text(' ', strip=True), clean(d.find(class_='body'))] for d in rd.select('#pain-list > details')])
AGES = dict(lead=rd.select_one('#view-ages .map-card p').get_text(' ', strip=True), z=R['AGE_ZONES'], ch=[i['data-key'] for i in rd.select('#view-ages img[data-key]')])
MAPS = []
for i in ('svg-elements-map','svg-zones-map'):
    c = rd.find(id=i).find_parent(class_='map-card'); MAPS.append([c.find('h3').get_text(strip=True), c.find('p').get_text(' ', strip=True), str(rd.find(id=i).find('svg') or ''), [x['data-key'] for x in c.select('img[data-key]')]])
FERT = cards('#fertility-list > details'); KIDS = cards('#kids-list > details')
CH = {}
for g in R['GALLERY_GROUPS']:
    for i in g['images']: CH[i['key']] = [g['title'] + ', ' + i['cap'], g['title']]
for f in rd.select('#fertility-list .fert-fig, #kids-list .fert-fig'):
    k = f.find('img')['data-key']; CH[k] = [f.find('figcaption').get_text(' ', strip=True).replace('תרשים טיפול: ',''), 'ילדים' if k.startswith('kid') else 'פריון, הריון ולידה']
for k in AGES['ch']: CH.setdefault(k, ['מעגלי זמנים','מעגלי זמנים'])
for k, n in (('elements_chart','מפת ארבעת היסודות בכף הרגל'),('zones_chart','קווי האורך')): CH.setdefault(k, [n, 'מפת האיברים המלאה'])
CHARTS = {k: dict(t=v[0], g=v[1], src=IMG[k], st=STEPS.get(k,'')) for k, v in CH.items() if k in IMG}
# תרשימי פריון וילדים: ציור חדש, keter-charts.json, שנוצר ב־make-keter-charts.py. שלושה תרשימים מהקורס היו שכובים, וכאן הם מיושרים
for k, v in json.load(open(os.path.join(here, 'keter-charts.json'), encoding='utf-8')).items():
    c = CHARTS[k]; c.update(tf=v['v'], src=f'img/tf/{k}.webp'); v['note'] and c.update(note=v['note']); v['intro'] and c.update(intro=v['intro'])
    v.get('tv') and c.update(tv=v['tv']); v.get('cap') and c.update(cap=v['cap']); v.get('loc') and c.update(loc=1)
    if v['st']: c['st'] = f"<ol>{v['st']}</ol>"
for l in open(os.path.join(here, 'keter-chart-inner.txt'), encoding='utf-8').read().split('\n'):
    if l and not l.startswith('//'): k, v = l.split(': ', 1); CHARTS[k]['inn'] = v.strip()
z = re.search(r'zones\s*=\s*(\[\s*\{.*?\n\])\.filter', rsrc, re.S)[1]
FX = {'תריסריון':'לבלב ותריסריון','קנה הנשימה':'קנה הנשימה','ושט':'ושט'}
Z = json.loads(z); al = {a: o['n'] for o in ORG.values() for a in o['alias'] if o['n'] not in ('המעי הגס','היפופיזה (בלוטת יותרת המוח)')}
def zo(q):
    if q['mapLabel'] in FX: return FX[q['mapLabel']]
    if q['name'] == 'המעי הדק והמעי הגס': return 'מעי דק' if 'דק' in q['mapLabel'] else 'המעי הגס'
    if q['name'] == 'ההיפותלמוס וההיפופיזה': return 'היפופיזה (בלוטת יותרת המוח)' if 'היפופ' in q['mapLabel'] else 'היפותלמוס'
    return al[q['name']]
ZONES = [[q['mapLabel'], zo(q), re.sub(r'(\d+\.\d)\d*', r'\1', q['shape'])] for q in Z if q['name'] in al]
sv = bd.select_one('.bm-figure svg'); [x.extract() for x in sv.select('.bm-zone,defs,.bm-aura,.bm-chakra,.bm-glow')]
# ---------- חומר משלים, נערך ידנית ב־keter-more.txt ----------
MORE, XS = [], {}
def mline(x): return re.sub(r'\[\[(#[^|\]]+)\|([^\]]+)\]\]', r'<a href="\1">\2</a>', esc(x))
def mclose():
    if not MB: return
    k, r = MB[0], MB[1:]; h = ''
    if k == '+': h = '<dl class="k-dl">' + ''.join(f'<div><dt>{mline(a)}</dt><dd>{mline(b)}</dd></div>' for a, b in r) + '</dl>'
    if k == '|': h = '<table class="k-tb"><thead><tr>' + ''.join(f'<th scope="col">{mline(c)}</th>' for c in r[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td data-h="{esc(r[0][i])}">{mline(c)}</td>' for i, c in enumerate(q)) + '</tr>' for q in r[1:]) + '</tbody></table>'
    MORE[-1]['s'][-1][1] += h; MB.clear()
MB, cat = [], None
for l in open(os.path.join(here, 'keter-more.txt'), encoding='utf-8'):
    l = l.strip()
    if l.startswith('//'): continue
    if l.startswith('+ '):
        a, b = l[2:].split(': ', 1)
        if MB and MB[0] != '+': mclose()
        if not MB: MB.append('+')
        MB.append((a, b)); continue
    if l.startswith('| '):
        c = [x.strip() for x in l.strip('|').split('|')]
        if MB and MB[0] != '|': mclose()
        if not MB: MB.append('|')
        assert len(MB) == 1 or len(MB[1]) == len(c), l
        MB.append(c); continue
    mclose()
    if not l: continue
    if l.startswith('@@ '): i, a, n, d = [x.strip() for x in l[3:].split('|')]; MORE.append(dict(id=i, a=a, n=n, d=d, by=[], p='', s=[]))
    elif l.startswith('%% '): cat = l[3:]; XS[cat] = []
    elif l.startswith('> '): n, b, *e = [x.strip() for x in l[2:].split('|')]; XS[cat].append(dict(title=n, body=b, emo=(e or [''])[0]))
    elif l.startswith('## '): MORE[-1]['s'].append([l[3:], ''])
    elif l.startswith('### '): MORE[-1]['s'][-1][1] += f'<h4>{mline(l[4:])}</h4>'
    else: MORE[-1]['s'][-1][1] += f'<p>{mline(l)}</p>'
mclose()
SIGNS = [dict(k=c['key'], n=c['label'], it=c['items'] + XS.pop(c['key'], [])) for c in R['SIGN_CATEGORIES']]; assert not XS, XS.keys()
# ההסבר לכל שורה בטבלת חמש הדרגות
inf = json.loads(re.search(r'INFO = (\{"?.*?\});', open(os.path.join(here, 'body-map.html'), encoding='utf-8').read())[1])
for g in BG:
    for c in g[2]:
        if c[0] == 'חמש הדרגות': c[2] += '<h4>מה אומרת כל שורה</h4><dl class="k-dl">' + ''.join(f'<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in inf.items()) + '</dl>'
# הפניות ללשוניות של האתרים המקוריים, שאין להן משמעות כאן
for d in LEARN + DEEP:
    for x in d['s']: x[1] = x[1].replace('בלשונית תרגול, בקופסת כלים ליום יום', 'בתרגול המלא').replace('בלשונית <strong>תרגול</strong>', 'בתרגול המלא').replace('בלשונית <b>תרגול</b>', 'בתרגול המלא').replace('בלשונית תרגול', 'בתרגול המלא').replace('בלשונית הלימוד, תחת ״שאלות ותשובות״', 'ב<a href="#deep:sheelot">שאלות ותשובות</a>').replace('בראש לשונית התרגול', 'ב<a href="#shem">שמות ואותיות</a>').replace('בלשונית משפטי החיזוק', 'ב<a href="#strong">משפטי החיזוק</a>').replace('בלשונית ההתבוננות', 'בתרגול ההתבוננות').replace('(ראו האלף בית האשורי בראש לשונית התרגול)', '(ראו <a href="#shem">שמות ואותיות</a>)')
for d in LEARN:
    for x in d['s']: x[1] = x[1].replace('כהה, כמו .', 'כהה, כמו ב<a href="#shem:plain">תמונת השם</a>.')
for m in MAPS: m[1] = m[1].replace(' לחצו על אזור למעבר לפרק המתאים.', '')

data = dict(fsx=json.load(open(os.path.join(here, 'keter-foot-extra.json'), encoding='utf-8')), yom=json.load(open(os.path.join(here, 'keter-yom.json'), encoding='utf-8')), tef=json.load(open(os.path.join(here, 'keter-tefila.json'), encoding='utf-8')), fsd=json.load(open(os.path.join(here, 'keter-foot-sides.json'), encoding='utf-8')), more=MORE, systems=SYS, organs=list(ORG.values()), conds=COND, condAlias=ALIAS, els=EL, sefs=SEFS, deep=DEEP, learn=LEARN, verses=VERSES, strong=STRONG, stam=STAM, shem=SHEM, shemB=SHEMB, yoman=YOMAN, bg=BG, hist=sect('view-ch1'), signs=SIGNS, toes=R['TOES'], pain=PAIN, ages=AGES, maps=MAPS, fert=FERT, kids=KIDS, charts=CHARTS, chk=json.load(open(os.path.join(here, 'keter-chakras.json'), encoding='utf-8')), gln=json.load(open(os.path.join(here, 'keter-glands.json'), encoding='utf-8')), spn=json.load(open(os.path.join(here, 'keter-spine.json'), encoding='utf-8')), ft=json.load(open(os.path.join(here, 'keter-foot.json'), encoding='utf-8')), body=json.load(open(os.path.join(here, 'keter-body.json'), encoding='utf-8')))
js = '/* נוצר אוטומטית על ידי make-keter-data.py. לא עורכים ידנית. */\nconst K = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n'
js = js.replace(' (5 עד 10 אחוזים מהנשים)', '').replace('ומופיעה אצל 5 עד 10 אחוזים מהנשים', 'והיא שכיחה מאוד').replace('קשורים הוליסטית ל', 'קשורים ל')
open(os.path.join(here, 'keter-data.js'), 'w', encoding='utf-8').write(js)
# גרסת החומר נכתבת בתוך keter.html, כדי שהטלפון לא יחזיק חומר ישן עם עמוד חדש
import hashlib
kh = os.path.join(here, 'keter.html'); ht = open(kh, encoding='utf-8').read(); h2, dn = re.subn(r"const DV = '\w*'", f"const DV = '{hashlib.md5(js.encode()).hexdigest()[:8]}'", ht); assert dn == 1
if h2 != ht: open(kh, 'w', encoding='utf-8').write(h2)
print(len(js.encode())//1024, 'KB', '| organs', len(ORG), '| with foot', sum(bool(o['foot']) for o in ORG.values()), '| conds', len(COND), '| with both', sum(bool(c['foot'] and c['phys']) for c in COND), '| charts', len(CHARTS), '| signs', sum(len(c['it']) for c in data['signs']), '| foot zones', len(ZONES), 'of', len(Z), '| dropped', len(DROP))
print('learn', [(d['id'], len(d['s']), sum(len(flat(h)) for _, h in d['s'])) for d in LEARN], 'verses', sum(len(v[1]) for v in VERSES), 'strong', sum(len(v[1]) for v in STRONG['g']), 'stam', len(STAM), [s['k'] for s in SHEM], len(SHEMB), sum(len(g[1]) for g in YOMAN))
print('deep', [(d['id'], len(d['s']), sum(len(flat(h)) for _, h in d['s'])) for d in DEEP]); print('sefs', [(s['name'], sum(len(flat(h)) for _, h in s['sec'] + s['main'] + s['off'])) for s in SEFS])
if os.environ.get('DROPLOG'): open(os.environ['DROPLOG'], 'w').write('\n'.join(f'{a}: {b}' for a, b in DROP))
