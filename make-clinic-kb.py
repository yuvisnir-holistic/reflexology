#!/usr/bin/env python3
# מכין לקליניקה (האפליקציה הפרטית ב־Claude) עותק טקסט של כל החומר של כתר: kb/keter.txt
# מריצים אחרי make-keter-data.py:  python3 make-clinic-kb.py <תיקיית יעד>   ואז מעלים את הקובץ לקליניקה בשם kb/keter.txt
# כל שורה עומדת בפני עצמה: [סוג: שם · סעיף] הטקסט
import json, re, sys, os, html
here = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(here, 'keter-data.js'), encoding='utf-8').read(); K = json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
out, seen = [], set()
def plain(h):
    h = re.sub(r'</(p|div|li|h\d|tr|q|ul|section)>|<br ?/?>', '\n', str(h)); h = html.unescape(re.sub(r'<[^>]+>', ' ', h))
    return [x for x in (re.sub(r'\s+', ' ', l).strip() for l in h.split('\n')) if x]
def add(kind, name, sec, v):
    if not v: return
    ps = []
    for x in (v if isinstance(v, (list, tuple)) else [v]): ps += plain(x) if isinstance(x, str) else [json.dumps(x, ensure_ascii=False)]
    buf = ''
    def flush(b):
        b = b.strip()
        if not b: return
        line = f'[{kind}: {name}{" · "+sec if sec else ""}] {b}'
        if line not in seen: seen.add(line); out.append(line if line[-1] in '.:,?!' else line + '.')
    for p in ps:
        for s in ([p] if len(p) < 900 else re.split(r'(?<=[.?!]) ', p)):
            if len(buf) + len(s) > 850: flush(buf); buf = ''
            buf += (' ' if buf else '') + (s if s[-1] in '.:,?!;' else s + '.')
    flush(buf)
def walk(kind, name, sec, v):
    'רשימות של [כותרת, תוכן] בכל עומק'
    if isinstance(v, str): add(kind, name, sec, v)
    elif isinstance(v, (list, tuple)):
        if len(v) >= 2 and isinstance(v[0], str) and len(v[0]) < 120 and not v[0].rstrip().endswith('.'):
            for x in v[1:]: walk(kind, name, (sec + ' · ' if sec else '') + plain(v[0])[0] if plain(v[0]) else sec, x)
        else:
            for x in v: walk(kind, name, sec, x)
    elif isinstance(v, dict):
        n = v.get('title') or v.get('n') or v.get('name') or v.get('label') or (v.get('t') if 'b' in v else '') or ''
        for k, x in v.items():
            if k in ('title', 'n', 'name', 'k', 'id', 'color', 'src', 'chakraColor', 'to', 'by', 'p', 'ch', 'ex'): continue
            if k == 't' and x == n: continue
            walk(kind, name, ' · '.join(filter(None, [sec, n])), x)
ELN = {k: v['name'] for k, v in K['els'].items()}; SYS = {s['id']: s['n'] for s in K['systems']}
for s in K['systems']: add('מערכת', s['n'], '', s['d']); [add('מערכת', s['n'], 'בכף הרגל', ' '.join(map(str, f))) for f in s['foot']]
LB = {'func': 'תפקיד בגוף', 'mean': 'המשמעות', 'path': 'כשיש קושי', 'pl': 'מצבים', 'foot': 'בכף הרגל', 'footx': 'בכף הרגל, השלמה לפי המפה והיסודות', 'qa': 'מה לשאול', 'prac': 'תרגול', 'refl': 'שאלה לעצמי', 'more': 'עוד', 'extra': 'עוד', 'cond': 'מצבים קשורים'}
for o in K['organs']:
    add('איבר', o['n'], 'שיוך', f"יסוד {' ו'.join(ELN.get(e, e) for e in o['el'])}, ספירת {o['sef']}, {SYS.get(o['sys'], '')}." if o.get('el') else f"ספירת {o.get('sef','')}, {SYS.get(o['sys'],'')}.")
    for k, v in o.items():
        if k == 'cond': add('איבר', o['n'], LB[k], ', '.join(v))
        elif k in LB: add('איבר', o['n'], LB[k], v)
        elif k not in ('n', 'sys', 'el', 'sef', 'ch', 'ex', 'alias') and isinstance(v, (str, list)): walk('איבר', o['n'], '', v)
XB = {'sum': 'בקצרה', 'feel': 'מה מרגישים', 'phys': 'מה קורה בגוף', 'emo': 'מה זה מספר', 'el': 'לפי היסודות', 'foot': 'איפה מסתכלים בכף הרגל', 'work': 'מה עושים בטיפול', 'day': 'מה עוזר ביום יום', 'ask': 'מה לשאול', 'doc': 'מתי לפנות לבדיקה'}
CB = {'sym': 'מה מרגישים', 'phys': 'מה קורה בגוף', 'emo': 'מה זה מספר'}
for c in K['conds']:
    for k, v in c.items():
        if k == 'x': [add('מצב', c['n'], XB[f], '. '.join((': '.join(filter(None, y)) if isinstance(y, list) else y).rstrip('.') for y in l) + '.') for f, l in v.items()]
        elif k in CB and k in c.get('x', {}): continue
        elif k == 'sym' and 'feel' in c.get('x', {}): continue
        elif k in CB: add('מצב', c['n'], CB[k], v)
        elif k == 'foot': [(add('מצב', c['n'], 'בכף הרגל', f['t']), add('מצב', c['n'], 'מה מחפשים בכף הרגל', '. '.join(f['s']))) for f in v]
        elif k not in ('n', 'g', 'sys', 'ch', 'ex', 'org', 'el') and isinstance(v, (str, list)): walk('מצב', c['n'], '', v)
EB = {'tagline': '', 'essence': 'מהות', 'balanced': 'באיזון', 'positive': 'כוחות', 'excess': 'עודף', 'deficiency': 'חוסר', 'pathologies': 'מצבים', 'defense': 'מנגנון הגנה', 'practice': 'העבודה', 'more': 'עוד', 'inv': 'חדירה של יסוד אחר', 'foot': 'בכף הרגל', 'emo': 'רגשות', 'week': 'תרגול שבועי'}
for e in K['els'].values():
    for k, v in e.items():
        if k != 'name' and k not in ('color', 'bg'): walk('יסוד', e['name'], EB.get(k, ''), v)
for s in K['sefs']:
    add('ספירה', s['name'], 'בקצרה', '. '.join(f'{a}: {s[b]}' for a, b in [('איכות', 'quality'), ('פנימיות', 'inner'), ('כוח', 'force'), ('בגוף', 'body'), ('צבע', 'colorName'), ('מיקום', 'ln')] if s.get(b)))
    add('ספירה', s['name'], 'מה לשאול', s['ask']); add('ספירה', s['name'], 'מתח', s['stress']); walk('ספירה', s['name'], '', s['sec'])
for c in K['chk']['c']:
    n = {'keter':'כתר','ayin':'עין שלישית','garon':'גרון','lev':'לב','shemesh':'מקלעת השמש','min':'מין','basis':'בסיס'}[c['k']]
    add('צ׳אקרה', n, 'בקצרה', f"מיקום: {c['at']}. בלוטה: {c['gl']}. גיל: {c['ag']}. חוש: {c['se']}. קריסטלים: {c['cr']}")
    for k, l in (('es','המהות'),('ok','באיזון'),('no','בחוסר איזון'),('sf','הקשר לספירות'),('as','מה לשאול')): add('צ׳אקרה', n, l, c[k])
    for k, l in (('bd','בגוף'),('wk','עבודה פנימית')): add('צ׳אקרה', n, l, [f'{a}: {b}' for a, b in c[k]])
for a, b in K['chk']['about']: add('צ׳אקרות', a, '', b)
for g in K['signs']:
    for i in g['it']: walk('סימן בכף הרגל, ' + g['n'], plain(i['title'])[0], '', {k: v for k, v in i.items() if k != 'title'})
for x in K['toes']: add('בוהן', x['name'], '', '. '.join(f'{a}: {x[b]}' for a, b in [('יסוד', 'elem'), ('בגוף', 'body'), ('מערכת', 'system'), ('איברים', 'organs'), ('חוש', 'sense'), ('גיל', 'age'), ('צ׳אקרה', 'chakra')] if x.get(b)))
walk('מיפוי כאב', 'בכף הרגל', '', list(K['pain'].values())); walk('מעגלי הזמנים', 'גיל ויסוד', '', list(K['ages'].values()))
walk('טיפול', 'פריון, הריון ולידה', '', K['fert']); walk('טיפול', 'ילדים', '', K['kids']); walk('רקע', 'רפלקסולוגיה', '', K['hist'])
for b in K['bg']: walk('רקע', b[0], '', b[1:])
for d in K['deep'] + K['learn']: walk('תרגול מלא' if d in K['deep'] else 'לימוד', d['n'], '', d['s'])
for d in K['more']: walk({'foot':'אבחון','treat':'במפגש','elements':'יסודות וספירות','tools':'לימוד'}[d['a']], d['n'], '', d['s'])
for g in K['gln']['g']: add('בלוטה', g['n'], 'המערכת האנדוקרינית', 'מפרישה: ' + g['ho'] + ' ' + g['d'] + ' סימנים: ' + g['x'])
add('בלוטות', 'המערכת האנדוקרינית', '', ' '.join(K['gln']['intro'] + [K['gln']['not'][0], K['gln']['also'][0]]))
for v in K['spn']: add('חוליה', v[1], 'האזור בגוף', v[2] + '. איברים: ' + ', '.join(v[3]))
for n, x in re.findall(r"'([^']+)':'([^']+)'", re.search(r'const FST = \{(.*?)\};', open(os.path.join(here, 'keter.html'), encoding='utf-8').read())[1]): add('ספירה', n, 'המקום בכפות הרגליים', x)
for g in K['verses']: add('פסוקים', plain(g[0])[0], '', [f'{v[0]} ({v[1]})' for v in g[1]])
for g in K['strong']['g']: add('משפטי חיזוק', g[0], '', g[1])
for g in K['yoman']: add('יומן התרגול', g[0], '', g[1])
for g in K['shemB']: walk('שמות ואותיות', g[0], '', g[1:])
p = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '.', 'keter.txt'); open(p, 'w', encoding='utf-8').write('\n'.join(out)); print(len(out), 'שורות', os.path.getsize(p), 'bytes', max(map(len, out)))
