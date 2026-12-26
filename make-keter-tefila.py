#!/usr/bin/env python3
"""ברכות השחר וקריאת שמע שעל המיטה, בשלושה נוסחים. קורא מ־tefila-src וכותב keter-tefila.json. אחריו מריצים make-keter-data.py.
הנוסח מסורתי. ההערות והכותרות נכתבו לכתר. השם נכתב כמו בפסוקים של כתר: יְהוָ׳ה."""
import json, os, re
here = os.path.dirname(os.path.abspath(__file__)); src = os.path.join(here, 'tefila-src')
M = '[\u0591-\u05BD\u05BF-\u05C7]*'
bare = lambda s: re.sub('[\u0591-\u05BD\u05BF-\u05C7]', '', re.sub('<[^>]+>', '', s)).replace('־', ' ')
import unicodedata
N = lambda s: unicodedata.normalize('NFC', s)
# תיקוני ניקוד במקור
FIX = [tuple(N(w) for w in l.split('>')) for l in '''משֶׁה>מֹשֶׁה|קְדשִׁים>קְדֹשִׁים|תִירשְׁךָ>תִירֹשְׁךָ|שֶׁלֹא>שֶׁלֹּא|שֶתַּשְׁכִּיבֵנִי>שֶׁתַּשְׁכִּיבֵנִי|רֹאשִי>רֹאשִׁי|בְּמֶמוֹנִי>בְּמָמוֹנִי|כְּנֶגְדִי>כְּנֶגְדִּי|בְּגִלְגוּל>בְּגִלְגּוּל|וָחֳלֶיִם>וָחֳלָיִם|וָחֳלָיִים>וָחֳלָיִם|חֶלְקֵי>חֶלְקִי|לְחַיִים>לְחַיִּים|וְתַרְגִילֵנוּ>וְתַרְגִּילֵנוּ|תַּרְגִילֵנוּ>תַּרְגִּילֵנוּ|עַבֵרָה>עֲבֵרָה|יֵצֵר הַטוֹב>יֵצֶר הַטּוֹב|וְתַצִילֵנוּ מִשָׂטָן וּמִפֶגַע>וְתַצִּילֵנוּ מִשָּׂטָן וּמִפֶּגַע|וּמֵחָלָיִם>וּמֵחֳלָיִם|וּלשָׁלוֹם>וּלְשָׁלוֹם|בָּרוּךְ שֵּׁם>בָּרוּךְ שֵׁם'''.split('|')]
def clean(s):
    s = re.sub('[\u0591-\u05AF\u05BD\u05C0\u05C3]', '', s.replace('\u05C3', ':')) if 0 else re.sub('[\u0591-\u05AF\u05BD]', '', s.replace('׃', ':'))
    s = N(s.replace('\u05BA', '\u05B9').replace('\u05C7', '\u05B8').replace('\u05C0', ' ').replace('־ ', '־'))
    for x, y in FIX: s = s.replace(x, y)
    s = re.sub(f'י({M})ה{M}ו{M}ה{M}(?![א-ת])', lambda m: 'י'+m[1]+'הוָ׳ה', s)
    s = re.sub(r'<big>(.*?)</big>', r'\1', s); s = re.sub(r'</b><b>', '', s)
    s = re.sub(r'<(?!/?(?:b|small)\b)[^>]+>', '', s); return re.sub(r'\s+', ' ', s).strip()
# כותרת לכל קטע לפי המילים הראשונות, והערה קצרה
H = [('רבונו', 'לסלוח, לפני השינה', 'לעצור רגע, ולוותר למי שפגע היום.'), ('ברוך אתה יהוה אלהינו מלך העולם המפיל', 'ברכת המפיל', ''), ('ברוך (אתה', 'ברכת המפיל', 'יש נוהגים לומר את הברכה בלי שם ומלכות. המילים שבסוגריים נאמרות אז בהרהור בלבד.'), ('אל מלך נאמן', 'שמע', ''), ('שמע ישראל', 'שמע', ''), ('ואהבת', 'ואהבת', ''),
     ('והיה אם', 'והיה אם שמוע', ''), ('ויאמר יהוה אל משה', 'פרשת ציצית', ''), ('ויהי נעם', 'שיר של פגעים', 'תהילים צ״א'), ('ישב', 'שיר של פגעים', 'תהילים צ״א'), ('יהוה מה', 'תהילים ג׳', ''), ('השכיבנו', 'השכיבנו', ''), ('ברוך יהוה ביום', 'בידך אפקיד רוחי', ''), ('יראו עינינו', '', ''),
     ('המלאך', 'המלאך הגואל', ''), ('ויאמר אם', 'פסוקי שמירה', ''), ('ויאמר יהוה אל השטן', '', ''), ('הנה מטתו', None, '3 פעמים'), ('יברכך', 'ברכת כהנים', '3 פעמים'), ('הנה לא', '', '3 פעמים'), ('לישועתך', '', '3 פעמים'), ('בשם', 'בשם ה׳', '3 פעמים'), ('שיר המעלות', 'שיר המעלות', 'תהילים קכ״ח'), ('רגזו', '', '3 פעמים'), ('אדון עולם', 'אדון עולם', ''),
     ('יעלזו', 'פסוקי שמירה', ''), ('אנא יהוה', 'וידוי', 'לא אומרים בליל שבת, ובלילות שאין בהם תחנון.'), ('ליל א', 'אנא בכח', 'אומרים את כולו, וחוזרים 3 פעמים על השורה של אותו לילה.'), ('אתה תקום', '', '')]
def night(n):
    out = []
    for l in open(os.path.join(src, f'night_{n}.txt'), encoding='utf-8'):
        q = l.rstrip('\n').split('\t')
        if q[0] != 'P': continue
        s = q[-1].strip(); b = bare(s).strip()
        whole = re.fullmatch(r'<small>.*</small>', s)
        if whole and b.startswith('לשם יחוד'): out.append({'h': 'לשם ייחוד', 'n': '', 't': [clean(s[7:-8])]}); continue
        if whole and 'ברוך שם' in b: out[-1]['t'].append('<small>בלחש:</small> ' + clean(re.sub(r'</?small>|בלחש:', '', re.sub(r'<small>בלחש:</small>', '', s)))); continue
        if s.startswith('<small><small>') and 'ברוך' in b: out[-1]['t'].append(clean(s)); continue
        if whole and not s.startswith('<small>ליל'): continue        # הערות של המקור, לא נכנסות
        if b.startswith('וחוזר'): out[-1]['t'].append(clean(s)); continue
        h = next((x for x in H if b.startswith(x[0])), None)
        s = re.sub(r"<small>ג' פעמים</small>|<small>\(תהילים צ״א\)</small>", '', s)
        if h is None: out[-1]['t'].append(clean(s)); continue
        if (h[1] == '' and not h[2]) or (out and h[1] and out[-1]['h'] == h[1]): out[-1]['t'].append(clean(s)); continue
        out.append({'h': h[1] or '', 'n': h[2], 't': [clean(s)]})
    i = next(k for k, x in enumerate(out) if x['h'] == 'ואהבת') + 1; assert [x['h'] for x in out if x['h'] != 'לשם ייחוד'][:4] == ['לסלוח, לפני השינה', 'ברכת המפיל', 'שמע', 'ואהבת'], [x['h'] for x in out[:5]]
    if n == 'sefard':       # בסידורי ספרד אומרים את כל שלוש הפרשיות, ובסוף מזמורים א׳ עד ד׳
        P = [x for g in night('ashkenaz') for x in g[1] if x['h'] in ('והיה אם שמוע', 'פרשת ציצית')]; assert len(P) == 2; out[i:i] = P
        ps = [clean(l.split('\t')[-1].strip()) for l in open(os.path.join(src, 'psalms_1_4.txt'), encoding='utf-8')]; assert len(ps) == 4
        out += [{'h': 'תהילים ' + x, 'n': 'יש סידורים שמסיימים במזמורים א׳ עד ד׳.' if k == 0 else '', 't': [s]} for k, (x, s) in enumerate(zip(('א׳', 'ב׳', 'ג׳', 'ד׳'), ps))]
    a, rest = out[:i], out[i:]; g = [['העיקר', a]]
    k = next((k for k, x in enumerate(rest) if x['h'] not in ('והיה אם שמוע', 'פרשת ציצית')), 0)
    if k: g.append(['המשך קריאת שמע', rest[:k]])
    rest = rest[k:]
    if n == 'edot':
        j = next(k for k, x in enumerate(rest) if x['h'] == 'וידוי'); g += [['פסוקי שמירה', rest[:j]], ['וידוי ואנא בכח', rest[j:]]]
    else:
        j = next(k for k, x in enumerate(rest) if x['h'] == 'השכיבנו'); m = next(k for k, x in enumerate(rest) if x['h'] == 'פסוקי שמירה'); o = next(k for k, x in enumerate(rest) if x['h'] == 'שיר המעלות')
        g += [['מזמורים לשמירה', rest[:j]], ['השכיבנו והמלאך הגואל', rest[j:m]], ['פסוקי שמירה', rest[m:o]], ['שיר המעלות ואדון עולם', rest[o:]]]
    return g
SH = [('מודה', 'מודה אני', 'עוד במיטה, מיד כשמתעוררים.'), ('נטילת', 'נטילת ידיים', ''), ('אשר יצר', 'אשר יצר', ''), ('שנתת בי', 'אלהי נשמה', '')]
def morning(n):
    d = json.load(open(os.path.join(src, f'morning_{n}.json'), encoding='utf-8')); tx = lambda l: [clean(i['t']) for i in l if i['k'] == 'p']
    S, Bl, T = tx(d['start']), tx(d['brachot']), tx(d['torah'])
    if n == 'sefard': T = S[4:]; S = S[:4]
    if n == 'edot': S += Bl[:3]; Bl = Bl[3:]
    assert len(S) == 4, len(S); o = []
    for s, (k, h, nt) in zip(S, SH): assert k in bare(s), (k, s); o.append({'h': h, 'n': nt, 't': [s]})
    i = next(k for k, s in enumerate(Bl) if 'המעביר' in bare(s)); assert i == 14, i
    o.append({'h': 'ברכות השחר', 'n': 'את ״שעשה לי כל צרכי״ לא אומרים בתשעה באב וביום הכיפורים.' if n != 'ashkenaz' else '', 't': Bl[:i]}); o.append({'h': 'המעביר שינה, ויהי רצון', 'n': '', 't': Bl[i:]})
    return [['ברכות השחר', o], ['ברכות התורה', [{'h': '', 'n': '', 't': T}]]]
R = [[k, nm, {'n': night(k), 'm': morning(k)}] for k, nm in (('ashkenaz', 'אשכנז'), ('sefard', 'ספרד'), ('edot', 'עדות המזרח'))]
R = json.loads(N(json.dumps(R, ensure_ascii=False)).replace(N('<b>ישֵׁב</b>'), N('<b>יֹשֵׁב</b>')))
json.dump(R, open(os.path.join(here, 'keter-tefila.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# שיר של יום: יום, מזמור, ההתחלה של כל אחד. הנוסח מתוך המסורה (הקרי), ביום רביעי גם שלושת הפסוקים הראשונים של צ״ה
Y = [clean(l.split('\t')[1].strip()) for l in open(os.path.join(src, 'shir_shel_yom.txt'), encoding='utf-8')]; assert len(Y) == 7
Y = [[d, n, s.replace(N('הוֹפִיַע'), N('הוֹפִיעַ'))] for (d, n), s in zip((('יום ראשון', 'כ״ד'), ('יום שני', 'מ״ח'), ('יום שלישי', 'פ״ב'), ('יום רביעי', 'צ״ד'), ('יום חמישי', 'פ״א'), ('יום שישי', 'צ״ג'), ('שבת', 'צ״ב')), Y)]
json.dump(Y, open(os.path.join(here, 'keter-yom.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__':
    for k, nm, v in R:
        for w in 'nm':
            for g, l in v[w]:
                print('==', nm, w, g)
                for x in l: print('   ', x['h'] or '-', '|', x['n'], '|', len(x['t']), '|', bare(x['t'][0])[:50], '…', bare(x['t'][-1])[-40:])
