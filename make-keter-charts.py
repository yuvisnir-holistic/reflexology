#!/usr/bin/env python3
"""תרשימי הטיפול של פריון, הריון ולידה ושל ילדים, על ציור כף הרגל של כתר (כף רגל ימין, מצד הסוליה).
יוצר את keter-charts.json (ציור אחד לכל תרשים, וכל סימן יודע לאיזה שלב הוא שייך) ואת img/tf/*.webp (תמונות קטנות לרשימות ולתשובות).
הטקסט של השלבים מגיע מ־reflexology.html. אדום: עבודה ותנועה. כחול: זונים, הזרמה ותמיכה. מקווקו: חיבור בין שני אזורים.
להזזת סימן: לשנות את המספרים שלו כאן, ואז  CHROME=/usr/bin/google-chrome python3 make-keter-charts.py && CHROME=/usr/bin/google-chrome python3 make-keter-data.py"""
import json, math, os, re
here = os.path.dirname(os.path.abspath(__file__))
R, B, G = '#C23B2A', '#1F5C9E', '#8D8D8D'
f = lambda x: f'{x:.1f}'.rstrip('0').rstrip('.')
nums = lambda d: [float(x) for x in re.findall(r'-?\d+\.?\d*', d)]
def ab(d): # H ו־V לקו רגיל, כדי שאפשר יהיה לחשב את כיוון החץ
    o = ''; x = y = 0
    for k, s in re.findall(r'([MLCQHV])([^MLCQHV]*)', d):
        n = nums(s)
        if k == 'H': x = n[0]; o += f'L{f(x)} {f(y)}'
        elif k == 'V': y = n[0]; o += f'L{f(x)} {f(y)}'
        else: o += k + s; x, y = n[-2:]
    return o
def head(d, c, z=9, back=False):
    n = nums(d); p = list(zip(n[::2], n[1::2]))
    if back: p = p[::-1]
    (x, y) = p[-1]; q = next(q for q in reversed(p[:-1]) if math.hypot(q[0]-x, q[1]-y) > 1); a = math.atan2(y-q[1], x-q[0])
    P = [(x+math.cos(a)*z*.9, y+math.sin(a)*z*.9)] + [(x+math.cos(a+s)*z, y+math.sin(a+s)*z) for s in (2.35, -2.35)]
    return f'<path d="M{" ".join(f(a)+" "+f(b) for a, b in P)}Z" fill="{c}" stroke="#fff" stroke-width="1.1" stroke-linejoin="round"/>'
def L(d, c=R, w=3, dash='', arrow=1, z=9, halo=1):
    d = ab(d); a = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="{w+2.6}" stroke-linecap="round" stroke-linejoin="round"/>' if halo and not dash else '') + \
        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{a}/>' + (head(d, c, z) if arrow else '')
def O(x, y, r=9, c=R, dot=0, dash='', ry=None): # עיגול
    a = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{r}" ry="{ry or r}" fill="{c}" fill-opacity="{0 if dash else .16}" stroke="{c}" stroke-width="2.6"{a}/>' + (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r*.42)}" fill="{c}"/>' if dot else '')
D = lambda x, y, r=5.5, c=R: f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.4"/>'
def spiral(x, y, r, c=B, turns=2.6):
    P = [(x+math.cos(t)*r*t/(turns*6.283), y+math.sin(t)*r*1.1*t/(turns*6.283)) for t in [i*turns*6.283/90 for i in range(4, 91)]]
    return L('M'+'L'.join(f'{f(a)} {f(b)}' for a, b in P), c, 2.8)
# ---- מיקומים ----
BIG = (232, 22); PIT = (231, 66); HYP = (193, 44); THY = (234, 146); VAG = (191, 146); HEART = (240, 226); SOL = (180, 311); ADR = (174, 382); KID = (170, 412); UT = (268, 600); OV = (87, 600); BLA = (258, 520); ANUS = (238, 648); EAR = (62, 214)
SPINE = 'M280 124C279 146 282 162 288 180C298 212 297 258 286 294C272 334 261 370 256 410C253 460 260 510 265 556C268 576 268 592 266 606'
TOES = [((232, 22), (232, 128)), ((143, 28), (160, 140)), ((99, 62), (120, 160)), ((62, 100), (86, 182)), ((33, 148), (54, 208))]
ZN = [((237, 30), (238, 670)), ((144, 34), (209, 690)), ((101, 68), (180, 694)), ((64, 106), (150, 690)), ((34, 152), (120, 668))]
ZP = ['M237 30C249 120 260 200 253 300C246 420 246 560 238 674', 'M145 34C160 140 205 210 200 310C197 430 213 560 208 692', 'M102 68C112 160 157 220 152 320C151 430 181 560 180 696', 'M65 104C74 190 106 240 104 330C107 440 147 560 152 688', 'M35 150C40 210 58 260 60 340C67 450 110 562 124 668']
def rev(d): n = nums(d); p = list(zip(n[::2], n[1::2]))[::-1]; return f'M{f(p[0][0])} {f(p[0][1])}C' + ' '.join(f'{f(a)} {f(b)}' for a, b in p[1:4]) + 'C' + ' '.join(f'{f(a)} {f(b)}' for a, b in p[4:7])
pt = lambda a, b: f'M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}'
zones = lambda c=B, up=0: ''.join(L(rev(d) if up else d, c, 2.2, z=8) for d in ZP)
toesdn = ''.join(L(pt(a, b), R, 2.8) for a, b in TOES)
toesup = lambda c=B, k=range(5): ''.join(L(pt(TOES[i][1], (TOES[i][0][0], TOES[i][0][1]-4)), c, 2.8) for i in k)
coaster = L('M42 220L30 146L39 144L70 206L57 98L68 96L104 188L94 60L105 58L142 172L138 26L150 26L188 150L220 140L226 18L237 18L238 128', R, 2.6)
spine = L(SPINE, R, 3); spinelow = L('M255 476C257 510 262 540 265 566C267 584 267 594 266 606', R, 4.4, z=12)
vagus = D(*VAG); solar = O(*SOL, 9, B); adrenal = O(*ADR, 6.5, B); kidney = O(*KID, 10)
def weave(x0, x1, ys, xs, c=R): return ''.join(L(f'M{x} {ys[0]-14}V{ys[-1]+14}', c, 1.8, arrow=0) for x in xs) + ''.join(L(f'M{x0} {y}H{x1}', c, 2.6) for y in ys)
earth = ''.join(D(x, y, 4.6, B) for x, y in ((112, 596), (150, 590), (190, 590), (230, 598), (118, 628), (156, 624), (196, 624), (134, 658), (174, 660), (212, 654)))
earth5 = ''.join(D(x, y, 4.6, B) for x, y in ((112, 598), (152, 592), (192, 596), (122, 636), (166, 638)))
zone5 = L('M88 606C84 540 68 480 52 420C44 384 36 340 33 292', R, 2.8) + ''.join(O(x, y, 4.5) for x, y in ((85, 572), (75, 512), (59, 448), (46, 390), (37, 332)))
heel = L('M112 722Q180 738 246 722', B, 4, arrow=0)
inf = L('M236 545C216 530 218 508 236 508C254 508 256 530 236 545C216 560 218 584 236 584C254 584 256 560 236 545', R, 2.6, arrow=0)
diaph = L('M36 326C86 296 140 302 178 311C218 319 262 307 288 288', R, 4.2, arrow=0)
earthline = L('M80 554Q176 530 266 546', R, 4.2, arrow=0)
lymph = L('M66 660Q42 610 50 548', B, 2.8, '5 5') + L('M292 662Q318 610 308 548', B, 2.8, '5 5')
ankle = O(74, 604, 21, R, dash='5 4', ry=30) + O(284, 604, 21, R, dash='5 4', ry=30) + head('M76 634L66 633', R) + head('M286 634L276 633', R)
colon = lambda c=B: L('M104 540C96 500 90 470 88 440C88 426 96 420 112 420L240 420', c, 3)
urin = L('M178 420C196 452 218 484 246 510', R, 2.8) + O(*BLA, 9)
arc = lambda a, x, dash, b=UT: L(f'M{a[0]+10} {a[1]}C{x} {a[1]+40} {x} {b[1]-90} {b[0]+11} {b[1]-4}', B, 2.4, dash, arrow=0)
CH = ['#B8322A', '#E0802B', '#DDB11E', '#2E9A4E', '#17A2A2', '#3B4FB0', '#8E44AD']; CP = [(265, 628), (264, 544), (284, 300), (291, 228), (262, 146), PIT, BIG]
dots = ''.join(D(x, y, 7.5, c) for (x, y), c in zip(CP, CH))
def lines(ks, y, c=R, half=0):
    o = ''
    for k, t in zip(ks, y):
        (ax, ay), (bx, by) = TOES[k]; x, q = ax+(bx-ax)*t, ay+(by-ay)*t; w = 15 if k == 0 else 10
        o += ''.join(L(f'M{f(x-w)} {f(q+s)}H{f(x+w)}', c, 2.8, arrow=0) for s in ((0,) if half else (-4.5, 4.5)))
    return o
# ---- התרשימים: (שלבים, ציור, מקומות המספרים) ----
T = {
'fert_t_cycle': [('3', earth, [(165, 690)]), ('2', spiral(160, 440, 52), [(160, 372)]), ('4', zone5, [(30, 470)]), ('5', weave(52, 196, (228, 250, 272), (84, 124, 164)), [(14, 250)]), ('6', coaster, [(8, 176)]), ('7', vagus, [(180, 172)]), ('8', D(*BIG), [(258, -6)]), ('9', spine, [(306, 330)]), ('11', inf, [(204, 522)]), ('12', O(*HEART, 9, B)+arc(HEART, 346, '7 5'), [(326, 420)]), ('13', O(*PIT, 9, B)+arc(PIT, 400, '2 5'), [(367, 300)]), ('1 10', O(*UT, 12), [(292, 628), (268, 636)]), ('14', heel, [(266, 730)])],
'fert_t_pcos': [('2', ''.join(L(d, B, 2.2, z=8) for d in ZP[::-1]), [(20, 440)]), ('1', toesdn, [(8, 180)]), ('5', spiral(160, 440, 52, R), [(160, 372)]), ('3', vagus, [(180, 172)]), ('4', spine, [(306, 330)]), ('7', O(*HYP, 8, B), [(182, 8)]), ('8', O(*PIT, 9, B), [(308, 66)]), ('9', O(*THY, 11, B), [(312, 140)]), ('10', inf, [(204, 522)]), ('12', O(*HEART, 9, B)+arc(HEART, 346, '7 5'), [(326, 420)]), ('11 12', O(*UT, 12)+O(*OV, 12), []), ('11', L('M96 612Q178 690 258 612', B, 2.4, '7 5', arrow=0), [(178, 634)])],
'fert_t_endo': [('8', earth, [(165, 690)]), ('8', zone5, [(30, 470)]), ('1', ''.join(L(d, B, 2.4, z=8) for d in ZP[::-1]), [(8, 184)]), ('3', L('M102 68C112 160 157 220 152 320C151 430 181 560 180 690', R, 2.8)+diaph, [(118, 334)]), ('4', O(*EAR, 8, B), [(82, 226)]), ('6', O(42, 250, 11)+L('M56 250H214', R, 3), [(12, 244)]), ('5', L('M48 284H226', R, 3), [(12, 288)]), ('10', O(180, 330, 9, B, 1), [(204, 338)]), ('2', spine, [(306, 330)]), ('7', O(*HEART, 9, B)+O(*UT, 12)+arc(HEART, 346, '7 5'), [(326, 420)]), ('9', inf, [(204, 522)]), ('11', heel, [(266, 730)])],
'fert_t_lining': [('1', O(*HYP, 8), [(182, 8)]), ('2', O(*PIT, 10), [(308, 66)]), ('3', vagus, [(180, 172)]), ('5', O(*OV, 11), [(44, 640)]), ('6', O(*UT, 11), [(312, 640)])],
'fert_t_male': [('3', L('M178 690C168 670 188 660 178 640C168 620 188 610 176 590C166 570 184 560 172 540C160 520 178 510 166 490C154 470 172 460 160 440C150 420 166 410 156 390C146 370 164 360 154 340C144 320 160 310 150 290C140 270 152 262 142 244', B, 2.8), [(190, 566)]), ('2', coaster+spine+L('M262 622C250 686 214 704 180 704C130 704 98 660 90 600C82 530 62 470 48 410C36 350 28 300 34 246', R, 2.6), [(8, 176), (306, 330)]), ('8', diaph+solar, [(110, 290)]), ('9', O(110, 362, 46, B, dash='6 5', ry=22)+spiral(160, 454, 30, B, 1.9), [(110, 362)]), ('10', earthline, [(108, 528)]), ('4', earth5, [(180, 672)]), ('5', kidney+urin+L('M80 590C76 560 70 530 64 500', R, 2.8), [(194, 398), (38, 500)]), ('6', O(*OV, 13)+O(*UT, 13), [(50, 640), (310, 640)]), ('7', O(*HYP, 8, B)+O(*PIT, 9, B)+L('M183 42C60 20 -44 170 -24 330C-12 460 30 560 74 596', B, 2.4, '7 5', arrow=0), [(-26, 330)]), ('11', O(*HEART, 9, B)+arc(HEART, 356, '2 5'), [(334, 420)]), ('12', inf, [(204, 522)]), ('13', heel, [(266, 730)])],
'fert_t_nausea': [('9', zones(), [(20, 440)]), ('4', O(236, 367, 30, B, ry=9)+spiral(160, 460, 32, B, 1.9), [(272, 384), (112, 470)]), ('1', L('M197 162C197 210 200 250 204 282', R, 3.2), [(222, 214)]), ('2', O(206, 300, 9), [(232, 292)]), ('3', weave(212, 270, (322, 336, 350), (226, 246)), [(306, 340)]), ('6', vagus+solar+O(*ADR, 6.5, B), [(174, 168), (156, 300), (146, 376)]), ('8', kidney, [(198, 418)]), ('7', heel, [(266, 730)])],
'fert_t_trim2': [('1', weave(58, 226, (218, 242, 266), (90, 134, 178))+L('M214 292V178', R, 2.8), [(12, 236)]), ('2', diaph, [(12, 326)]), ('3', O(180, 332, 9, B, 1), [(154, 340)]), ('7', colon()+spiral(160, 478, 30, B, 1.9), [(68, 500)]), ('5 9', kidney, []), ('5', '', [(146, 398)]), ('9', urin, [(290, 510)]), ('6', heel, [(266, 730)])],
'fert_t_labor': [('5', colon()+spiral(160, 478, 30, B, 1.9), [(68, 500)]), ('7', vagus, [(180, 172)]), ('8', solar, [(154, 316)]), ('9', O(*ADR, 6.5)+kidney, [(198, 396)]) ],
'fert_t_puerperium': [('6', zones(up=1), [(20, 440)]), ('4', vagus+solar+O(*ADR, 6.5, B), [(174, 168), (156, 300), (146, 376)]), ('5', kidney, [(198, 418)]), ('1', O(*OV, 11)+O(*UT, 11), [(44, 640), (312, 640)])],
'fert_t_urine': [('4', spine, [(306, 330)]), ('1 3', kidney+urin, [(140, 412), (204, 494)]), ('5', O(*PIT, 9, B)+L('M241 66C420 110 410 440 270 516', B, 2.4, '2 5', arrow=0), [(369, 250)])],
'fert_t_hemorrhoids': [('6', earth5, [(140, 676)]), ('7', vagus+solar+O(*ADR, 6.5, B), [(174, 168), (156, 300), (198, 372)]), ('2', O(*HEART, 10, B), [(264, 214)]), ('3', spinelow, [(232, 500)]), ('4', O(*ANUS, 10), [(214, 660)]), ('8', heel, [(266, 730)])],
'fert_t_calm': [('1 2', zones(), [(20, 440), (20, 470)]), ('3', toesdn, [(8, 180)]), ('5', spine, [(306, 400)]), ('4', L('M100 640Q180 660 262 636', B, 4, arrow=0)+L('M112 676Q180 704 246 672', R, 4, arrow=0), []), ('6', dots, [(312, 300)])],
'fert_t_balance': [('1', ''.join(L(d, B, 2.4, z=8) for d in ZP[::-1]), [(8, 184)]), ('2', spine, [(306, 400)]), ('3', ''.join(O(a[0], a[1]+4, 11) for a, b in TOES), [(6, 150)]), ('4', L('M40 268L104 286', R, 3)+L('M280 268L214 286', R, 3)+L('M130 690L158 640', R, 3), [(12, 262)]), ('5', O(*EAR, 8, B), [(82, 226)]), ('8', dots, [(312, 300)]), ('7', O(*HYP, 8, B), [(182, 8)]), ('6', O(*PIT, 12, B), [(308, 66)])],
'fert_t_chakras': [('', L(SPINE, '#9A8F86', 3, arrow=0), [])] + [(str(i+1), f'<circle cx="{x}" cy="{y}" r="13" fill="{c}" stroke="#fff" stroke-width="2"/><text x="{x}" y="{y+5}" fill="#fff">{i+1}</text>', []) for i, ((x, y), c) in enumerate(zip(CP, CH))],
'kid_gas': [('2', colon(R), [(68, 500)]), ('4', L('M164 486V664', B, 3.6, z=12), [(138, 600)]), ('1', spiral(160, 478, 32, R, 1.9), [(206, 452)]), ('3', O(*ANUS, 10), [(212, 664)])],
'kid_constipation': [('2', colon(R)+''.join(D(x, y, 6.5, c) for x, y, c in ((99, 520, R), (91, 482, G), (88, 446, R), (124, 420, G), (164, 420, R), (204, 420, G))), [(64, 482)]), ('4', L('M164 486V664', B, 3.6, z=12), [(138, 600)]), ('1', spiral(160, 478, 32, R, 1.9), [(206, 452)]), ('3', O(*ANUS, 10, B, 1), [(212, 664)])],
'kid_diarrhea': [('1', O(*ANUS, 12, B, 1), [(208, 664)])],
'kid_reflux': [('2', L('M192 162C200 230 206 300 196 360C186 420 160 460 158 520', R, 3), [(212, 400)]), ('4', L('M36 326C86 296 140 302 178 311C218 319 262 307 284 292', R, 3.6), [(12, 326)]), ('3', spiral(176, 314, 24, B, 1.9), [(142, 292)]), ('1', O(*VAG, 10, B, 1), [(164, 160)])],
'kid_teeth': [('1', lines(range(5), (.35, .3, .3, .3, .3)), [(6, 130)])],
'kid_ears': [('1', lines((3, 4), (.85, .85)), [(100, 214)]), ('2', L(pt(TOES[4][1], TOES[4][0]), B, 3.4, z=11), [(8, 148)])],
'kid_eyes': [('1', lines((1, 2), (.92, .92), half=1), [(150, 176)]), ('2', L('M156 120L143 24', B, 3.2)+L('M114 138L99 58', B, 3.2), [(110, 14)])],
'kid_nose': [('1', O(232, 66, 24), [(302, 66)]), ('2', toesup(), [(4, 150)])],
'kid_fever': [('2', zones(R), [(20, 440)])],
'kid_bedwetting': [('1', O(*PIT, 15, B)+spine, [(258, 26), (306, 330)]), ('3', O(*EAR, 8), [(84, 226)]), ('4', L('M178 420C196 452 218 484 246 510', R, 2.8)+O(*BLA, 11, B, 1), [(196, 486)]), ('5', L('M130 610V548', R, 3.6, z=12)+L('M190 610V548', R, 3.6, z=12), [(160, 594)]), ('6', L('M246 66C420 110 410 440 272 514', B, 2.4, '2 5', arrow=0), [(371, 250)]), ('2', heel, [(266, 730)])],
}
# שלבים שלא מצוירים, ומה לכתוב לידם
NOTE = {'fert_t_endo': {'1': 'מהאצבעות כלפי מטה, לכל האורך'}, 'fert_t_balance': {'1': 'מהאצבעות כלפי מטה, לכל האורך'}, 'fert_t_pcos': {'6': 'בגב כף הרגל'}, 'fert_t_lining': {'7': 'לא על הציור', '8': 'לא על הציור'}, 'fert_t_male': {'1': 'כל כף הרגל'}, 'fert_t_nausea': {'5': 'ברגל שמאל'}, 'fert_t_trim2': {'4': 'ברגל שמאל'}, 'fert_t_labor': {'1': 'כל כף הרגל', '6': 'ברגל שמאל'}, 'fert_t_hemorrhoids': {'5': 'ברגל שמאל'}, 'kid_gas': {'5': 'בגוף'}, 'kid_bedwetting': {'7': 'הילד דוחף'}}
ZRT = 'עובדים עם הזרת, בעדינות, ומתחילים ברגל ימין. כל רגל לחוד.'
INTRO = {
'fert_t_chakras': 'עובדים על הצ׳אקרות מתוך התכוונות, בעיסוי עדין. המיקומים הם לאורך עמוד השדרה.',
'fert_t_labor': 'הסיבובים והסחיטה של גיד אכילס נעשים על הקרסול ומאחורי העקב, ולכן הם מופיעים בצד הפנימי ובצד החיצוני.',
'kid_gas': 'קפלי אוויר ואדמומיות באזור המים, באמצע כף הרגל, מעידים על גזים. ' + ZRT,
'kid_constipation': ZRT, 'kid_nose': ZRT,
'kid_diarrhea': 'שלשול הוא לרוב ניקוי של הגוף. לא עוצרים אותו אם ההורה לא ביקש, וגם אז מפנים לבדיקה רפואית.',
'kid_reflux': 'ריפלוקס יכול לגרום גם לתסמינים נשימתיים ולאסתמה. אם אין שיפור אחרי גיל שנה וחצי, חוזרים להמשך בירור רפואי.',
'kid_teeth': 'האצבעות, יסוד האוויר, מייצגות את הלסת, החניכיים והשיניים. הקווים מסמנים את האצבעות, והעבודה עצמה היא על הצד העליון שלהן. בכף היד: אצבע שלנו בתוך אצבעות התינוק, ושאר האצבעות עובדות על גב האצבעות.',
'kid_ears': 'כדאי לשאול את ההורים גם על שיווי משקל ועל שינה, כי האוזן הפנימית קשורה לשניהם. ' + ZRT + ' בכף היד: אצבעות 4 ו־5, הפרק התחתון בצד העליון, מצד לצד.',
'kid_eyes': ZRT + ' בכף היד: אצבעות 2 ו־3, הפרק התחתון בצד העליון, מצד לצד.',
'kid_fever': 'חום הוא תגובה בריאה של מערכת החיסון. לא עוצרים אותו, אלא עוזרים לגוף להוציא אותו, ולכן כל התנועות ממרכז הגוף החוצה. עובדים בלי מכנס. בכף היד: מהמרפק, משיכה דרך כף היד והחוצה, בצד העליון. אצל תינוק עד גיל שלושה חודשים, קודם בדיקה רפואית.'}
STEPS = {'fert_t_chakras': [('בסיס', 'עצם הזנב, בתחתית הרפלקס של עמוד השדרה, בעקב.'), ('מין', 'בגבול שבין המים לאדמה.'), ('מקלעת השמש', 'בגבול שבין האש למים.'), ('לב', 'אזור הלב, בצד הפנימי של הכרית.'), ('גרון', 'בלוטת התריס, בבסיס הבוהן.'), ('עין שלישית', 'ההיפופיזה, במרכז הבוהן.'), ('כתר', 'האצטרובל, בראש הבוהן.')]}
CALM = '<g class="t" data-s="4"><g class="bd"><rect x="166" y="640" width="36" height="21" rx="10.5"/><text x="184" y="655.5">4:2</text></g><g class="bd"><rect x="166" y="682" width="36" height="21" rx="10.5"/><text x="184" y="697.5">4:1</text></g></g>'
BASE = '<g class="ln"><path d="M36 328C86 298 140 304 178 312C218 320 262 308 290 288"/><path d="M80 554Q176 530 267 546"/></g>'
import keter_sys_charts as SY
WHOLE = SY.WHOLE
T['fert_t_male'].append(('1', WHOLE, [(16, 690)])); T['fert_t_labor'].append(('1', WHOLE, [(16, 690)])); T['kid_bedwetting'].append(('7', WHOLE, [(16, 690)]))
def badge(n, x, y): return f'<g class="bd"><circle cx="{x}" cy="{y}" r="11.5"/><text x="{x}" y="{y+4.9:g}">{n}</text></g>'
def svg(k):
    a = b = ''; xs = [0, 303]; ys = [-4, 712]
    for s, d, P in T[k]:
        n = s.split(); a += f'<g class="t" data-s="{s}">{d}</g>' if s else d
        for i, (x, y) in enumerate(P): m = n[i] if len(n) > 1 else n[0]; b += f'<g class="t" data-s="{m}">{badge(m, x, y)}</g>'; xs += [x-14, x+14]; ys += [y-14, y+14]
        if s and ('M' in d or 'cx' in d):
            q = [float(v) for v in re.findall(r'c?x="(-?[\d.]+)"', d)]; xs += [v for v in q]
    if k == 'fert_t_calm': b += CALM
    s = ''.join(d for _, d, _ in T[k])
    if 'M66 660' in s: xs += [38, 322]
    if 'M112 722' in s: ys += [738]
    if '758L' in s or '760L' in s: ys += [764]
    if '-34L' in s: ys += [-38]
    if '-44 170' in s: xs += [-34]
    if '400 ' in s or '410 440' in s: xs += [384]
    x0, x1, y0, y1 = min(xs)-6, max(xs)+6, min(ys)-6, max(ys)+6
    return f'<svg class="k-tf" viewBox="{x0:g} {y0:g} {x1-x0:g} {y1-y0:g}" role="img"><image href="img/charts/foot_art.webp" x="-14" y="-14" width="330" height="740"/>{BASE}{a}{b}</svg>'
if __name__ == '__main__':
    out = {k: dict(v=svg(k), note=NOTE.get(k, {}), intro=INTRO.get(k, ''), st=''.join(f'<li><b>{a}.</b> {b}</li>' for a, b in STEPS.get(k, []))) for k in T}
    import keter_sys_charts as S; out.update(S.render(S.build(globals()), BASE, badge)) # תרשימי המערכות
    # ---- אזורים שמתווספים לסוליה כשבוחרים מערכת, מתוך תרשימי המיקומים: [מערכת, שם, איבר, ציור, רגליים, הסבר] ----
    X0 = S.build(globals())
    def pk(k, n, foot='B'):
        s = next(x for x in X0[k]['st'] if x[0] == n); return s[2][foot] if isinstance(s[2], dict) else s[2]
    E = lambda x, y, rx, ry, c: f'<ellipse class="z" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" fill-opacity=".9" stroke="#4F6B45" stroke-width="1.8"/>'
    FX = [['immune', 'בלוטות הלימפה של הצוואר והחזה', 'מערכת הלימפה', ''.join(E(x, y+13, 6.5, 13, '#7DB07A') for x, y in ((183, 158), (134, 172), (96, 194), (62, 214))), 'RL', 'בין האצבעות.'],
        ['immune', 'שקד שלישי', 'שקדים', pk('immune_loc', 'שקד שלישי'), 'RL', 'בצד הפנימי של הבוהן.'], ['immune', 'העצמות הגדולות, מח העצם', 'תאי הדם הלבנים', pk('immune_loc', 'עצמות גדולות'), 'RL', 'כל אזור האדמה, בעקב.'],
        ['nervous', 'עצבי הפנים', 'מערכת העצבים (כללי)', pk('nerves_loc', 'עצבי הפנים'), 'RL', 'בצד הבוהן שפונה לאצבע 2.'], ['nervous', 'מקלעת הכתף', 'מערכת העצבים (כללי)', pk('nerves_loc', 'מקלעת הכתף'), 'RL', 'מתחת לאצבע 5.'], ['nervous', 'מקלעת המותן', 'מקלעת מותני', pk('nerves_loc', 'מקלעת המותן'), 'RL', 'בצד החיצוני, מעל העקב.'], ['nervous', 'עצב האישיאס', 'מערכת העצבים (כללי)', pk('nerves_loc', 'עצב האישיאס'), 'RL', 'רצועה לרוחב העקב, ומהמרכז שלה כלפי מטה.'], ['nervous', 'מרכז הערנות', 'מערכת העצבים (כללי)', pk('nerves_loc', 'מרכז הערנות'), 'RL', 'בקצה העקב.'],
        ['endocrine', 'מקלעת המותן', 'מקלעת מותני', pk('nerves_loc', 'מקלעת המותן'), 'RL', 'בצד החיצוני, מעל העקב.'], ['endocrine', 'אזור התגובה לתריס', 'בלוטת התריס והפאראתריס', pk('hormone_loc', 'אזור התגובה לתריס'), 'RL', 'בקשת, מסביב לכרית של הבוהן.'],
        ['cardio', 'עוטף הלב', 'עוטף הלב (פריקרד)', pk('cardio_loc', 'עוטף הלב'), 'RL', 'בקשת, מסביב ללב.'], ['cardio', 'כלי הדם של חגורת הכתפיים', 'כלי הדם', pk('cardio_loc', 'כלי הדם של חגורת הכתפיים'), 'RL', 'רצועה מתחת לאצבעות.'], ['cardio', 'כלי דם עורקיים', 'כלי הדם', pk('cardio_loc', 'כלי דם עורקיים', 'L'), 'L', 'מהלב לצד החיצוני, למטה ומסביב לעקב. ברגל שמאל.'], ['cardio', 'כלי דם ורידיים', 'כלי הדם', pk('cardio_loc', 'כלי דם ורידיים', 'R'), 'R', 'מהעקב, בצד החיצוני, בחזרה אל הלב. ברגל ימין.'], ['cardio', 'אזור התגובה של הלב', 'הלב', pk('cardio_loc', 'אזור התגובה של הלב', 'L'), 'L', 'בכתף, ברגל שמאל.'],
        ['respiratory', 'מיתרי הקול', 'קנה הנשימה', pk('respiratory_loc', 'מיתרי הקול'), 'RL', 'בבסיס הבוהן.'], ['respiratory', 'גרון ולוע', 'קנה הנשימה', pk('respiratory_loc', 'גרון ולוע'), 'RL', 'מתחת למיתרי הקול.'],
        ['movement', 'רקות', 'גולגולת', pk('movement_loc', 'רקות'), 'RL', 'בצד הבוהן שפונה לאצבע 2, למעלה.'], ['movement', 'שרירי הלסת', 'שרירי השלד (כללי)', pk('movement_loc', 'שרירי הלסת'), 'RL', 'מתחת לרקות.'], ['movement', 'מותניים', 'גב תחתון', pk('movement_loc', 'מותניים'), 'RL', 'בצד החיצוני, מעל העקב.'], ['movement', 'רגליים', 'כפות רגליים', pk('movement_muscles', 'רגליים'), 'RL', 'בקצה העקב.'],
        ['reproductive', 'מערכת המין הכללית', 'מיניות ואינטימיות', pk('sexual_loc', 'מערכת המין הכללית'), 'RL', 'במרכז העקב.']]
    assert all(x[3] for x in FX); json.dump(FX, open(os.path.join(here, 'keter-foot-extra.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    import keter_side_charts as W; V, M = W.build(globals()) # גב כף הרגל והצדדים
    for k, v in W.render(V, badge).items(): out[k]['tv'] = v
    json.dump([list(m) for m in M], open(os.path.join(here, 'keter-foot-sides.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(out, open(os.path.join(here, 'keter-charts.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import base64, io
    os.makedirs(os.path.join(here, 'img/tf'), exist_ok=True); art = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(here, 'img/charts/foot_art.webp'), 'rb').read()).decode()
    CSS = '.ln path{fill:none;stroke:#8A5A48;stroke-width:1.3;stroke-dasharray:3 4;opacity:.65}.k-tf text{font:700 14px Arial;text-anchor:middle}.bd :is(circle,rect){fill:#fff;stroke:#24352F;stroke-width:1.5}.bd text{fill:#24352F}'
    with sync_playwright() as p:
        g = p.chromium.launch(executable_path=os.environ.get('CHROME')).new_page(viewport=dict(width=760, height=1300))
        for k, v in out.items():
            g.set_content(f'<body style="margin:0;background:#fff"><style>{CSS}svg{{height:1300px;display:block}}</style>' + v['v'].replace('img/charts/foot_art.webp', art)); g.wait_for_timeout(60)
            Image.open(io.BytesIO(g.locator('svg').screenshot())).convert('RGB').save(os.path.join(here, f'img/tf/{k}.webp'), quality=82, method=6)
    print(len(out), sum(len(v['v']) for v in out.values())//1024, 'KB')
