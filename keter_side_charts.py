"""גב כף הרגל, הצד הפנימי והצד החיצוני: סימנים לתרשימים, ואזורים למפה הראשית (#map:fside). נקרא מתוך make-keter-charts.py.
הציורים: make-keter-foot-sides.py. כף רגל ימין, ובתרשימים שב־LEFT היפוך לרגל שמאל. גב: 303 על 740, הבוהן משמאל. פנימי: 680 על 400, אצבעות משמאל. חיצוני: 680 על 400, אצבעות מימין."""
import math, re
from keter_sys_charts import dark, mir, org, FT
def build(G):
    L, O, D, spiral, R, B, ab = (G[k] for k in ('L', 'O', 'D', 'spiral', 'R', 'B', 'ab'))
    ov = lambda x, y, r, c, ry=None, rot=0: f'<ellipse class="z" cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="{c}" fill-opacity=".88" stroke="{dark(c, .6)}" stroke-width="1.8"' + (f' transform="rotate({rot} {x} {y})"' if rot else '') + '/>'
    z = lambda d, c, o=.6: f'<path class="z" d="{ab(d)}Z" fill="{c}" fill-opacity="{o}" stroke="{dark(c, .6)}" stroke-width="1.8" stroke-linejoin="round"/>'
    st = lambda d, c, w: f'<path d="{ab(d)}" fill="none" stroke="#fff" stroke-width="{w+3}" stroke-linecap="round" stroke-linejoin="round"/><path d="{ab(d)}" fill="none" stroke="{dark(c, .8)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    m = lambda s: mir(s, 680)
    gaps = [(119, 168), (163, 194), (199, 212), (233, 236)]
    # ---- גב ----
    T = {}
    T['teeth'] = ''.join(st(f'M{a} {b}L{c} {d}', q, 5) for q, dy in (('#8A5A48', 0), ('#F2DFC4', 12)) for a, b, c, d in ((38, 78+dy, 104, 78+dy), (134, 74+dy, 164, 79+dy), (171, 106+dy, 199, 112+dy), (206, 140+dy, 231, 147+dy), (238, 178+dy, 259, 186+dy)))
    T['tons'] = ov(112, 184, 6, '#C9D9B4', 11)+ov(127, 188, 6, '#C9D9B4', 11)
    T['vagus'] = ov(119, 172, 7, '#F0C94F', 14)
    T['lymf'] = ''.join(ov(x, y+6, 6, '#C9D9B4', 14) for x, y in gaps)
    T['eso'] = st('M120 176C118 210 114 250 106 292', '#EBC79C', 8)
    T['air'] = st('M120 196C122 226 124 250 126 276', '#A9C9D8', 8)
    T['breast'] = ov(170, 262, 48, '#E3AFC0', 24, 14)
    T['ear'] = ov(228, 262, 12, '#A8D3BE')
    T['circ'] = ov(186, 236, 9, '#E79A84')
    T['gall'] = ov(246, 306, 10, '#A3C593')
    T['up'] = z('M22 236C70 214 190 232 262 268C264 288 262 304 258 322C190 300 90 296 32 306C24 282 20 260 22 236', '#A9C9D8', .5)
    T['mid'] = z('M34 314C92 304 190 308 256 330C252 356 248 382 242 408C180 396 100 394 50 402C44 372 38 342 34 314', '#F1CFA2', .55)
    T['low'] = z('M52 410C102 402 180 404 240 416C234 446 226 476 222 502C170 496 100 494 58 500C58 470 56 440 52 410', '#E0B09A', .6)
    T['pel'] = z('M58 508C100 502 170 504 220 510C222 530 226 546 230 560C170 584 100 584 48 556C54 540 58 524 58 508', '#C9D9B4', .6)
    down = lambda a, b, xs=((62, 86), (108, 114), (152, 140), (200, 172)), c=B: ''.join(L(f'M{p+(q-p)*(a-240)/300:g} {a}L{p+(q-p)*(b-240)/300:g} {b}', c, 2.8) for p, q in xs)
    # ---- פנימי ----
    I = {}
    SP = 'M52 300C96 322 116 322 142 330C192 340 246 314 292 304C360 292 422 308 480 326C516 336 544 336 566 330'
    I['spine'] = st(SP, '#D8CDB6', 9)
    I['ton3'] = ov(84, 300, 11, '#C9D9B4', 8); I['thm'] = ov(166, 318, 30, '#E9C98A', 13, 4)
    I['bla'] = z('M388 324C390 298 440 296 452 334C430 330 410 326 388 324', '#EADB96', .9)
    I['ureth'] = st('M446 316C480 300 508 276 528 250', '#EADB96', 6)
    I['ute'] = ov(548, 258, 22, '#E3AFC0'); I['pro'] = z('M478 344C478 318 512 318 520 354C504 352 490 348 478 344', '#C9D9B4', .9)
    I['tube'] = st('M530 244C480 246 440 204 414 146', '#E3AFC0', 6); I['ach'] = st('M588 52C586 100 588 150 596 190', '#D8CDB6', 15)
    I['bone'] = z('M446 336C470 290 520 262 602 226C636 252 640 290 636 306C628 344 600 358 562 358C520 358 480 346 446 336', '#C9B79A')
    I['alert'] = z('M560 356C616 354 640 326 638 284C628 312 602 338 560 342', '#C9B79A', .9); I['sac'] = ov(556, 262, 22, '#A9CDE8')
    ankI = L('M440 176C438 246 528 252 532 186C532 140 450 134 442 168', R, 3); ALI = L('M480 344C540 368 650 366 640 286', R, 3.4, z=11)
    sh = lambda d, k: 'M'+' '.join(f'{v-(k if i % 2 else 0):g}' if i else f'{v:g}' for i, v in enumerate(0 for _ in ())) if 0 else re.sub(r'(-?\d+\.?\d*) (-?\d+\.?\d*)', lambda q: f'{q[1]} {float(q[2])-k:g}', d)
    sp3 = ''.join(L(sh(SP, k), R, 2.4, z=8) for k in (0, 10, 20))
    up = lambda c=R: L('M598 214C590 160 590 110 590 46', c, 4, z=12); dn = lambda c=B: L('M590 46C590 110 590 160 598 214', c, 4, z=12)
    LY = L('M560 344C628 344 648 290 610 214C598 170 596 110 598 44', B, 3.2, z=11)
    # ---- חיצוני (מצויר עם אצבעות משמאל, ונהפך) ----
    U = {}
    U['sho'] = ov(208, 318, 24, '#C9D9B4', 19); U['arm'] = st('M240 322C268 326 292 328 318 330', '#C9D9B4', 7); U['elb'] = ov(346, 332, 14, '#D8CDB6', 11)
    U['hip'] = z('M388 350C390 312 452 310 464 356C440 354 414 352 388 350', '#D8CDB6', .9); U['but'] = z('M474 356C490 314 540 292 640 288C644 330 614 360 560 362C530 362 500 360 474 356', '#E0B09A', .55)
    U['sac'] = ov(536, 276, 21, '#A9CDE8'); U['ova'] = ov(536, 276, 21, '#D9B6DE'); U['hj'] = st('M440 236C446 272 500 278 516 244', '#C9D9B4', 9)
    U['ach'] = st('M588 52C586 100 588 150 596 190', '#D8CDB6', 15); U['ear'] = ov(192, 276, 11, '#A8D3BE'); U['alert'] = z('M560 360C616 358 640 328 638 286C628 314 602 340 560 346', '#C9B79A', .9); U['tube'] = st('M524 262C478 262 436 214 412 152', '#E3AFC0', 6)
    ankU = L('M434 204C432 272 520 278 524 214C524 170 444 164 436 196', R, 3)
    U = {k: m(v) for k, v in U.items()}; ankU = m(ankU); LYU = m(LY); upU, dnU = m(up()), m(dn()); X = lambda *p: [(680-a, b) for a, b in p]
    V = {}
    def a(k, n, v, g, *p): V.setdefault(k, []).append((str(n), v, g, p))
    a('lymph_flow', 2, 'top', ''.join(L(f'M{x} {y+4}L{x-3} {y+44}', B, 3, z=7) for x, y in gaps), (176, 262)); a('lymph_flow', 4, 'top', down(290, 490), (16, 400)); a('lymph_flow', 5, 'top', L('M138 556C112 566 84 566 58 552', R, 3)+L('M150 556C178 566 204 568 226 556', R, 3), (144, 584)); a('lymph_flow', 7, 'top', T['tons'], (144, 146))
    a('lymph_flow', 5, 'in', ankI, (486, 112)); a('lymph_flow', 6, 'in', LY, (656, 210)); a('lymph_flow', 7, 'in', I['ton3'], (84, 246)); a('lymph_flow', 8, 'in', I['thm'], (166, 366)); a('lymph_flow', 11, 'in', I['bla']+I['ureth'], (420, 356)); a('lymph_flow', 4, 'in', L('M170 268C240 246 300 222 344 194', B, 3)+L('M190 292C262 268 330 244 380 206', B, 3), (232, 214)); a('lymph_flow', 5, 'out', ankU, *X((480, 140))); a('lymph_flow', 6, 'out', LYU, *X((656, 210)))
    a('immune_flow', 2, 'top', T['tons'], (144, 146)); a('immune_flow', 5, 'in', I['thm'], (166, 366)); a('immune_flow', 10, 'in', I['bone'], (546, 382))
    a('nerves_flow', 9, 'top', T['vagus'], (146, 206)); a('nerves_flow', 8, 'in', sp3, (300, 352)); a('nerves_flow', 6, 'in', ALI, (580, 384)); a('nerves_flow', 7, 'in', O(556, 262, 22), (600, 262))
    a('nerves_flow', 4, 'out', m(O(208, 318, 22)), *X((208, 276))); a('nerves_flow', 5, 'out', m(L('M236 322C290 330 340 330 396 336', R, 3)+O(426, 334, 22)), *X((330, 300))); a('nerves_flow', 7, 'out', m(O(536, 276, 21)), *X((580, 262)))
    a('movement_flow', 1, 'top', down(200, 480, c=R)+L('M88 500L104 690', R, 2.8)+L('M190 500L176 690', R, 2.8), (270, 380)); a('movement_flow', 11, 'top', mir(G['coaster_top'], 303), (276, 130))
    a('movement_flow', 4, 'in', L('M50 336C10 318 8 276 60 250', R, 3.6, z=11), (30, 246)); a('movement_flow', 6, 'in', sp3, (300, 352)); a('movement_flow', 7, 'in', O(566, 296, 36), (546, 236)); a('movement_flow', 8, 'in', ALI, (580, 384))
    a('movement_flow', 9, 'out', m(L('M560 340C480 346 420 334 360 332', R, 3)+O(346, 332, 13)+L('M330 330C296 328 266 326 238 322', R, 3)), *X((410, 306))); a('movement_flow', 10, 'out', m(O(208, 318, 24)), *X((208, 276))); a('movement_flow', 7, 'out', m(O(566, 300, 36)), *X((546, 240)))
    a('respiratory_flow', 6, 'top', ''.join(L(f'M{x} {y+8}L{x-6} {y+74}', B, 3) for x, y in gaps)+L('M52 200L58 276', B, 3), (152, 296)); a('respiratory_flow', 7, 'in', L('M52 300C96 322 116 322 142 330C176 336 206 330 236 320', R, 3.6), (150, 366))
    a('cardio_flow', 6, 'in', L('M124 324C176 340 230 322 276 308', R, 4), (200, 364)); a('cardio_flow', 7, 'in', I['thm'], (166, 276)); a('digest_flow', 15, 'in', up(), (556, 110))
    a('hormone_flow', 10, 'in', L('M548 258C480 252 440 208 414 146', R, 3)+O(548, 258, 22), (596, 262)); a('hormone_flow', 7, 'in', I['thm'], (166, 366)); a('hormone_flow', 10, 'out', m(O(536, 276, 21)), *X((580, 262)))
    a('emotional_flow', 4, 'in', L('M52 300C96 322 116 322 142 330C192 340 246 314 292 304C360 292 422 308 480 336C560 364 650 356 638 286', R, 3.2, z=11), (300, 340)); a('emotional_flow', 5, 'out', m(O(426, 334, 22)+L('M402 334C340 332 280 330 232 320', R, 3)), *X((330, 300)))
    # פריון וילדים
    a('fert_t_pcos', 6, 'top', ''.join(spiral(x, y, r, B, 1.9) for x, y, r in ((106, 262, 21), (150, 312, 21), (196, 282, 21))), (150, 360))
    a('fert_t_lining', 4, 'in', ankI, (486, 112)); a('fert_t_lining', 4, 'out', ankU, *X((480, 140))); a('fert_t_lining', 6, 'in', O(548, 258, 21), (596, 262)); a('fert_t_lining', 5, 'out', m(O(536, 276, 21)), *X((580, 262)))
    a('fert_t_labor', 2, 'in', ankI, (486, 112)); a('fert_t_labor', 3, 'in', up(), (556, 80)); a('fert_t_labor', 4, 'in', dn(), (628, 120)); a('fert_t_labor', 2, 'out', ankU, *X((480, 140)))
    a('fert_t_puerperium', 1, 'in', O(548, 258, 21), (596, 262)); a('fert_t_puerperium', 2, 'in', up(), (556, 80)); a('fert_t_puerperium', 3, 'in', ankI, (486, 112)); a('fert_t_puerperium', 1, 'out', m(O(536, 276, 21)), *X((580, 262)))
    a('fert_t_urine', 2, 'in', LY, (656, 210)); a('fert_t_urine', 1, 'in', I['bla'], (420, 356)); a('fert_t_urine', 4, 'in', L(SP, R, 3), (300, 344)); a('fert_t_urine', 2, 'top', down(230, 520), (270, 380))
    a('fert_t_trim2', 8, 'in', LY, (656, 210)); a('fert_t_trim2', 8, 'top', down(230, 520), (270, 380)); a('fert_t_hemorrhoids', 1, 'in', LY, (656, 210)); a('fert_t_hemorrhoids', 1, 'top', down(230, 520), (270, 380))
    a('fert_t_balance', 5, 'top', O(228, 262, 13), (260, 236)); a('fert_t_balance', 2, 'in', L(SP, R, 3), (300, 344))
    a('kid_teeth', 1, 'top', ''.join(L(f'M{p} {q}L{r} {s}', R, 3, z=7) for p, q, r, s in ((40, 84, 104, 84), (134, 82, 164, 87), (171, 114, 199, 120), (206, 148, 231, 155), (238, 186, 259, 194))), (18, 130))
    a('kid_ears', 1, 'top', L('M206 176L233 184', R, 3, z=7)+L('M236 204L258 211', R, 3, z=7), (276, 226)); a('kid_eyes', 1, 'top', L('M136 124L164 130', R, 3, z=7)+L('M173 150L200 157', R, 3, z=7), (200, 190))
    a('kid_fever', 1, 'top', L('M144 680C150 560 160 420 152 300C148 200 146 90 146 -16', B, 4, z=12), (190, 420))
    # הטחול: תמיד על רגל שמאל (הקואורדינטות כמו ברגל ימין, וההיפוך נעשה ב־render)
    SPL = org('טחול', 'L'); lift = L('M96 392V340', R, 3.6, z=12)
    for k, n in (('immune_flow', 6), ('immune_loc', 6), ('fert_t_trim2', 4), ('fert_t_labor', 6)): a(k, n, 'left', SPL, (50, 390))
    for k, n in (('fert_t_nausea', 5), ('fert_t_hemorrhoids', 5)): a(k, n, 'left', SPL+lift, (50, 390))
    a('fert_t_male', 9, 'left', SPL+spiral(160, 454, 30, B, 1.9), (50, 390))
    # מיקומים
    a('urinary_loc', 3, 'in', I['bla'], (420, 356)); a('urinary_loc', 4, 'in', I['ureth'], (478, 262)); a('urinary_loc', 5, 'in', I['ach'], (556, 100)); a('urinary_loc', 5, 'out', U['ach'], *X((556, 100)))
    a('immune_loc', 2, 'in', I['ton3'], (84, 246)); a('immune_loc', 4, 'in', I['thm'], (166, 366)); a('immune_loc', 10, 'in', I['bone'], (546, 382)); a('immune_loc', 2, 'top', T['tons'], (144, 146))
    a('nerves_loc', 8, 'out', U['sho'], *X((208, 276))); a('nerves_loc', 12, 'out', U['hip'], *X((426, 298))); a('nerves_loc', 14, 'out', U['alert'], *X((640, 370))); a('nerves_loc', 15, 'out', U['sac'], *X((582, 262))); a('nerves_loc', 16, 'out', U['ear'], *X((196, 236))); a('nerves_loc', 16, 'top', T['ear'], (262, 236)); a('nerves_loc', 6, 'top', T['vagus'], (146, 206)); a('nerves_loc', 17, 'in', I['spine'], (300, 344))
    a('movement_loc', 3, 'out', U['sho'], *X((208, 276))); a('movement_loc', 4, 'out', U['elb'], *X((346, 300))); a('movement_loc', 5, 'out', U['hip'], *X((426, 298))); a('movement_loc', 6, 'out', U['but'], *X((590, 384))); a('movement_loc', 9, 'out', U['hj'], *X((478, 246))); a('movement_loc', 10, 'out', U['ach'], *X((556, 100)))
    a('movement_loc', 7, 'top', T['up']+T['mid']+T['low'], (142, 268), (146, 354), (144, 452)); a('movement_loc', 8, 'top', T['pel'], (142, 540)); a('movement_loc', 10, 'in', I['ach'], (556, 100)); a('movement_loc', 11, 'in', I['spine'], (300, 344))
    a('movement_muscles', 5, 'in', I['spine'], (300, 344)); a('movement_muscles', 8, 'out', U['sho'], *X((208, 276))); a('movement_muscles', 9, 'out', U['arm'], *X((278, 296))); a('movement_muscles', 10, 'out', U['elb'], *X((346, 300)))
    # עמוד השדרה מהצד הפנימי, חמישה חלקים
    P = [tuple(float(v) for v in q) for q in re.findall(r'(-?\d+\.?\d*) (-?\d+\.?\d*)', SP)]; Q = []
    for i in range(0, len(P)-1, 3):
        for u in range(60): t = u/60; w = 1-t; Q.append(tuple(w**3*P[i][j]+3*w*w*t*P[i+1][j]+3*w*t*t*P[i+2][j]+t**3*P[i+3][j] for j in (0, 1)))
    for n, x0, x1, c, b in ((1, 52, 131, '#5E9BC4', (92, 350)), (2, 134, 329, '#6FAE84', (232, 350)), (3, 332, 429, '#D9A441', (381, 332)), (4, 432, 536, '#C47C5C', (484, 366)), (5, 539, 566, '#8E6FB0', (560, 372))):
        q = [p for p in Q if x0 <= p[0] <= x1]; d = 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in q[::4]+[q[-1]]); a('spine', n, 'in', f'<path d="{d}" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="butt"/><path d="{d}" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="butt"/>', b)
    a('respiratory_loc', 7, 'top', T['air'], (100, 234)); a('respiratory_loc', 8, 'top', ov(188, 268, 50, '#BFDCEA', 34, 14), (188, 268)); a('cardio_loc', 9, 'top', T['circ'], (216, 244)); a('cardio_loc', 3, 'in', I['thm'], (166, 366))
    a('digest_loc2', 2, 'top', T['teeth'], (18, 96)); a('digest_loc2', 3, 'top', T['eso'], (86, 246)); a('digest_loc2', 4, 'top', T['gall'], (274, 320)); a('digest_loc2', 5, 'in', I['ach'], (556, 100)); a('digest_loc2', 5, 'out', U['ach'], *X((556, 100)))
    a('hormone_loc', 5, 'in', I['thm'], (166, 366))
    a('sexual_loc', 3, 'in', I['ute'], (598, 262)); a('sexual_loc', 4, 'in', I['pro'], (500, 380)); a('sexual_loc', 5, 'in', I['tube'], (446, 214)); a('sexual_loc', 6, 'in', I['ach'], (556, 100)); a('sexual_loc', 2, 'out', U['ova'], *X((582, 262))); a('sexual_loc', 5, 'out', U['tube'], *X((446, 226))); a('sexual_loc', 7, 'top', T['breast'], (170, 262))
    # ---- למפה הראשית, הצד השני של הציור: [מבט, שם, איבר, ציור, הסבר, מקום השם] ----
    # מקום השם: [x, y] בתוך האזור, או [x, y, יישור, x2, y2] עם קו אל האזור
    sg = {n: next(g for s, v, g, _ in V['spine'] if s == str(n) and v == 'in') for n in range(1, 6)}
    M = [('top', 'גב עליון', 'גב עליון', T['up'], 'מתחת לאצבעות.', [62, 272]), ('top', 'גב אמצעי', 'גב אמצעי', T['mid'], 'באמצע הגב של כף הרגל.', [146, 358]), ('top', 'גב תחתון', 'גב תחתון', T['low'], 'לפני הקרסול.', [144, 456]), ('top', 'מפרקי האגן', 'אגן', T['pel'], 'ליד הקרסול.', [142, 542]),
        ('top', 'שד', 'השדיים', T['breast'], 'מתחת לאצבעות 2 עד 4.', [180, 270]), ('top', 'שיניים ולסת', 'שיניים', T['teeth'], 'הרצועה הכהה: הלסת העליונה. הבהירה: התחתונה.', [-14, 88, 'end', 38, 84]), ('top', 'ואגוס', 'עצב הוואגוס', ov(119, 160, 6, '#F0C94F', 11), 'בין הבוהן לאצבע 2.', [-14, 138, 'end', 113, 160]), ('top', 'שקדים', 'שקדים', T['tons'], 'בין הבוהן לאצבע 2.', [-14, 180, 'end', 106, 186]), ('top', 'ושט', 'ושט', st('M116 200C114 232 111 262 106 296', '#EBC79C', 8), 'מבין הבוהן לאצבע 2, כלפי הקרסול.', [-14, 222, 'end', 112, 232]), ('top', 'ריאות וצלעות', 'ריאות', '', 'באזור הגב העליון.', [-14, 264, 'end', 28, 268]), ('top', 'קנה הנשימה', 'קנה הנשימה', st('M130 202C131 226 130 244 128 262', '#A9C9D8', 7), 'ליד הוושט.', [-14, 306, 'end', 126, 262]),
        ('top', 'בלוטות הלימפה', 'מערכת הלימפה', ''.join(ov(x, y+8, 6, '#C9D9B4', 13) for x, y in gaps[1:]), 'לימפה צווארית ובית החזה. בין האצבעות.', [318, 210, 'start', 238, 242]), ('top', 'סירקולציה', 'כלי הדם', T['circ'], 'נקודת הסירקולציה, לאיזון זרימת הדם. בין זון 3 לזון 4.', [318, 252, 'start', 194, 236]), ('top', 'אוזן פנימית', 'אוזניים', T['ear'], 'שיווי משקל. מתחת לאצבעות 4 ו־5.', [318, 294, 'start', 240, 264]), ('top', 'כיס המרה', 'כיס המרה', T['gall'], 'ברגל ימין בלבד.', [318, 336, 'start', 256, 308]), ('top', 'לימפה של האגן', 'מערכת הלימפה', L('M138 578C112 588 84 588 58 574', B, 2.6)+L('M150 578C178 588 204 590 226 578', B, 2.6), 'מסביב לקרסול.', [318, 604, 'start', 232, 582]),
        ('in', 'צוואר', 'צוואר', sg[1], 'C1 עד C7. לאורך הבוהן.', [88, 400, 'middle', 92, 324]), ('in', 'גב', 'גב עליון', sg[2], 'T1 עד T12. לאורך הכרית והקשת.', [232, 400, 'middle', 232, 327]), ('in', 'מותן', 'גב תחתון', sg[3], 'L1 עד L5. בסוף הקשת.', [381, 400, 'middle', 381, 303]), ('in', 'עצה', 'אגן', sg[4], 'עצם העצה, לקראת העקב.', [484, 400, 'middle', 484, 327]), ('in', 'זנב', 'עצם הזנב (קוקסיס)', sg[5], 'עצם הזנב, בעקב.', [572, 400, 'middle', 550, 338]),
        ('in', 'שלפוחית', 'שלפוחית השתן', z('M384 306C388 280 438 278 450 312C428 306 406 304 384 306', '#EADB96', .9), 'בסוף הקשת, לפני העקב.', [262, 140, 'end', 412, 290]), ('in', 'שופכה', 'שלפוחית השתן', st('M446 300C480 288 504 272 526 254', '#EADB96', 6), 'מהשלפוחית אל מתחת לקרסול.', [296, 98, 'end', 472, 288]), ('in', 'חצוצרה או צינור הזרע', 'שחלות', I['tube'], 'קו שעולה מהעקב, לפני הקרסול.', [330, 56, 'end', 422, 160]),
        ('in', 'תימוס', 'בלוטת התימוס (עוטף הלב-תימוס)', ov(166, 306, 30, '#E9C98A', 12, 4), 'בצד הפנימי של הכרית.', [196, 182, 'end', 166, 294]), ('in', 'שקד שלישי', 'שקדים', ov(84, 292, 11, '#C9D9B4', 8), 'בצד הפנימי של הבוהן.', [136, 224, 'end', 84, 284]),
        ('in', 'גיד אכילס', 'גב תחתון', I['ach'], 'גב תחתון, ניקוז כללי של האגן, ואוקסיטוצין.', [668, 92, 'start', 598, 104]), ('in', 'רחם', 'רחם', I['ute'], 'בין הקרסול לעקב. אזור התגובה לרחם.', [668, 196, 'start', 570, 252]), ('in', 'נרתיק, פין וערמונית', 'מיניות ואינטימיות', ov(520, 300, 15, '#C9D9B4', 11), 'מתחת לרחם, קרוב לסוליה.', [668, 246, 'start', 536, 300]), ('in', 'מרכז הערנות', 'מערכת העצבים (כללי)', I['alert'], 'מסביב לעקב.', [668, 334, 'start', 626, 328]),
        ('out', 'ישבן', 'אגן', U['but'], 'כל העקב.', [112, 334]), ('out', 'מותניים', 'מקלעת מותני', U['hip'], 'גם מקלעת המותן.', [206, 400, 'middle', 244, 346]), ('out', 'מרפק וברך', 'מרפקים', U['elb'], 'באמצע הצד החיצוני.', [334, 400, 'middle', 334, 342]), ('out', 'יד', 'ידיים וזרועות', U['arm'], 'מהכתף אל המרפק.', [430, 400, 'middle', 410, 332]), ('out', 'כתף', 'כתפיים', U['sho'], 'מאחורי אצבע 5.', [500, 400, 'middle', 474, 336]),
        ('out', 'אוזן פנימית', 'אוזניים', U['ear'], 'שיווי משקל. ליד אצבעות 4 ו־5.', [526, 196, 'start', 494, 268]), ('out', 'גיד אכילס', 'גב תחתון', U['ach'], 'גב תחתון, ניקוז כללי של האגן, ואוקסיטוצין.', [24, 92, 'end', 84, 104]), ('out', 'מפרק הירך', 'ירכיים', U['hj'], 'מתחת לקרסול.', [24, 146, 'end', 170, 250]), ('out', 'שחלה או אשך', 'שחלות', U['ova'], 'בין הקרסול לעקב.', [24, 200, 'end', 124, 272]), ('out', 'מקלעת הסאקרום', 'מערכת העצבים (כללי)', '', 'באותו אזור של השחלה, וגם העכוז.', [24, 250, 'end', 126, 284]), ('out', 'מרכז הערנות', 'מערכת העצבים (כללי)', U['alert'], 'מסביב לעקב.', [24, 346, 'end', 52, 330])]
    return V, M
ART = {'left': ('foot_art', 330, 740, 303, 712), 'top': ('foot_top', 331, 740, 303, 726), 'in': ('foot_in', 708, 418, 680, 390), 'out': ('foot_out', 708, 418, 680, 390)}
LEFT = ('lymph_flow',) # תרשימים שהסוליה שלהם היא של רגל שמאל: גם הגב והצדדים בהיפוך, כמו במראה
BASE = '<g class="ln"><path d="M36 328C86 298 140 304 178 312C218 320 262 308 290 288"/><path d="M80 554Q176 530 267 546"/></g>'
def render(V, badge):
    o = {}
    for k, l in V.items():
        o[k] = {}
        for v in ('left', 'top', 'in', 'out'):
            q = [x for x in l if x[1] == v]
            if not q: continue
            n, iw, ih, w, h = ART[v]; xs, ys = [0, w], [-4, h if v in ('top', 'left') else 372]; a = b = ''
            lf = k in LEFT or v == 'left'
            for s, _, g, p in q:
                if lf: g = mir(g, w); p = [(w-x, y) for x, y in p]
                a += f'<g class="t" data-s="{s}">{g}</g>'
                for x, y in p: b += f'<g class="t" data-s="{s}">{badge(s, x, y)}</g>'; xs += [x-14, x+14]; ys += [y-14, y+14]
            x0, x1, y0, y1 = min(xs)-6, max(xs)+6, min(ys)-6, max(ys)+6
            if v == 'top' and min(ys) > -20 and 'kid_fever' == k: y0 = -34
            o[k][v] = f'<svg class="k-tf{" wide" if v in ("in", "out") else ""}" data-v="{v}" viewBox="{x0:g} {y0:g} {x1-x0:g} {y1-y0:g}" role="img"><image href="img/charts/{n}.webp" x="-14" y="-14" width="{iw}" height="{ih}"{f' transform="matrix(-1 0 0 1 {w} 0)"' if lf else ''}/>{BASE.replace('<g class="ln"', '<g class="ln" transform="matrix(-1 0 0 1 303 0)"') if v == 'left' else ''}{a}{b}</svg>'
    return o
