#!/usr/bin/env python3
"""גב כף הרגל והצדדים, באותו סגנון של ציור הסוליה (make-keter-foot.py). כף רגל ימין. יוצר img/charts/foot_top.webp, foot_in.webp, foot_out.webp.
גב: 303 על 740, אצבעות למעלה, הבוהן משמאל. צד פנימי: 680 על 400, אצבעות משמאל. צד חיצוני: 680 על 400, אצבעות מימין."""
import importlib.util, io, math, os
here = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('kf', os.path.join(here, 'make-keter-foot.py')); kf = importlib.util.module_from_spec(s); s.loader.exec_module(kf)
P = kf.PAL['warm']; toe = kf.toe; A, Bb, HI, SH, LN, CR = (P[k] for k in ('a', 'b', 'hi', 'sh', 'ln', 'cr'))
E = lambda x, y, a, b, f, o, r=0, bl='b': f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a}" ry="{b}" fill="{f}" opacity="{o}" filter="url(#{bl})" transform="rotate({r:.1f} {x:.1f} {y:.1f})"/>'
F = ''.join(f'<filter id="{i}" filterUnits="userSpaceOnUse" x="-120" y="-120" width="1000" height="1000"><feGaussianBlur stdDeviation="{d}"/></filter>' for i, d in (('b', 13), ('t', 7), ('s', 5.5), ('d', 9), ('n', 1.6)))
def nail(x, y, w, h, r): # ציפורן: מלבן מעוגל, קצה בהיר וברק
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({r:.1f})"><path d="M{-w} {h*.55}C{-w*1.06} {-h*.3} {-w*.86} {-h} 0 {-h}C{w*.86} {-h} {w*1.06} {-h*.3} {w} {h*.55}C{w*.8} {h*1.02} {-w*.8} {h*1.02} {-w} {h*.55}Z" fill="#F9DDD2" stroke="{LN}" stroke-width="1.2"/>'
            f'<path d="M{-w*.9} {-h*.45}C{-w*.7} {-h*.96} {w*.7} {-h*.96} {w*.9} {-h*.45}C{w*.5} {-h*.72} {-w*.5} {-h*.72} {-w*.9} {-h*.45}Z" fill="#FFF8F3"/><ellipse cx="{-w*.3}" cy="0" rx="{w*.22}" ry="{h*.5}" fill="#fff" opacity=".55"/></g>')
def tube(i, t, r, nl=None, frac=.40, full=None):
    """אצבע עם הצללה, שנמוגה לתוך הגוף בבסיס"""
    d, (x, y, rr, an, *_) = t; a = math.radians(an-90); L = 1
    ux, uy = math.cos(a), math.sin(a); L = full; bx, by = x-ux*(L-rr*1.05), y-uy*(L-rr*1.05)
    df = f'<linearGradient id="mg{i}" gradientUnits="userSpaceOnUse" x1="{bx:.1f}" y1="{by:.1f}" x2="{bx+ux*L*frac:.1f}" y2="{by+uy*L*frac:.1f}"><stop offset=".25" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="m{i}" maskUnits="userSpaceOnUse" x="-50" y="-50" width="900" height="900"><rect x="-50" y="-50" width="900" height="900" fill="url(#mg{i})"/></mask><clipPath id="c{i}"><path d="{d}"/></clipPath>'
    g = f'<g mask="url(#m{i})"><path d="{d}" fill="{Bb}"/><g clip-path="url(#c{i})">{E(x, y, rr*.95, rr*1.7, HI, .95, an, "t")}<path d="{d}" fill="none" stroke="{SH}" stroke-width="10" opacity=".45" filter="url(#s)"/></g><path d="{d}" fill="none" stroke="{LN}" stroke-width="1.6"/></g>'
    return df, g + (nl or '')
def T(bx, by, tx, ty, r, b): return toe(bx, by, tx, ty, r, b), math.hypot(tx-bx, ty-by)
def top():
    B = 'M277 160C292 180 301 214 297 256C293 306 274 350 264 404C256 452 253 492 257 530C261 554 272 570 270 594C268 616 251 628 247 652C243 684 245 712 245 770L103 770C103 712 105 686 98 656C93 638 74 628 73 604C72 580 84 562 82 536C78 494 62 468 50 414C35 350 23 300 30 252C34 226 46 208 62 198C104 176 152 160 196 152C226 146 254 146 277 160Z'
    TT = [T(232, 176, 232, 4, 53, 47), T(166, 190, 143, 20, 26.5, 25), T(126, 206, 99, 54, 24, 23), T(90, 222, 62, 92, 22, 21), T(58, 246, 33, 138, 20, 19)]
    df = f'<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6D6C5"/><stop offset=".3" stop-color="{A}"/><stop offset=".6" stop-color="{A}"/><stop offset="1" stop-color="{Bb}"/></linearGradient><clipPath id="c"><path d="{B}"/></clipPath><linearGradient id="lg" x1="0" y1="620" x2="0" y2="722" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="lm" maskUnits="userSpaceOnUse" x="-50" y="-50" width="420" height="860"><rect x="-50" y="-50" width="420" height="860" fill="url(#lg)"/></mask>'
    ten = ''.join(f'<path d="{d}" fill="none" stroke="{HI}" stroke-width="11" opacity=".75" filter="url(#t)"/><path d="{d}" transform="translate(-8 2)" fill="none" stroke="{SH}" stroke-width="5" opacity=".3" filter="url(#s)"/>' for d in ('M234 186C232 280 214 400 196 540', 'M164 202C172 300 176 420 178 540', 'M126 218C142 310 156 430 164 540', 'M92 236C112 320 136 440 150 540'))
    o = f'<path d="{B}{"".join(t[0][0] for t in TT)}" fill="{SH}" opacity=".24" filter="url(#d)" transform="translate(-4 12)"/>'
    ed = 'M279 163C292 180 301 214 297 256C293 306 274 350 264 404C256 452 253 492 257 530C261 554 272 570 270 594C268 616 251 628 247 652C243 684 245 712 245 770M103 770C103 712 105 686 98 656C93 638 74 628 73 604C72 580 84 562 82 536C78 494 62 468 50 414C35 350 23 300 30 252C32 236 38 224 45 214'
    o += ''.join(f'<path d="{x[0][0]}" fill="#F6D6C5"/>' for x in TT)
    o += f'<path d="{B}" fill="url(#g)"/><g clip-path="url(#c)">{E(168, 330, 74, 130, HI, .8)}{ten}{E(262, 420, 26, 130, SH, .30)}{E(58, 420, 20, 120, SH, .26)}'
    o += E(252, 590, 17, 20, HI, .95, 0, 't') + E(92, 606, 17, 20, HI, .95, 0, 't') + f'<path d="M232 566C226 584 228 606 240 620M112 580C118 598 116 618 106 632" fill="none" stroke="{SH}" stroke-width="7" opacity=".42" filter="url(#s)"/>'
    o += f'<path d="{ed}" fill="none" stroke="{SH}" stroke-width="19" opacity=".48" filter="url(#s)"/></g><path d="M279 163C292 180 301 214 297 256C293 306 274 350 264 404C256 452 253 492 257 530C261 554 272 570 270 594C268 616 251 628 247 652C243 684 245 712 245 770M103 770C103 712 105 686 98 656C93 638 74 628 73 604C72 580 84 562 82 536C78 494 62 468 50 414C35 350 23 300 30 252C32 236 38 224 45 214" fill="none" stroke="{LN}" stroke-width="1.7"/>'
    nl = [nail(232, 38, 25, 25, 0)] + [nail(t[0][1][0]+math.sin(math.radians(t[0][1][3]))*t[0][1][2]*.38, t[0][1][1]-math.cos(math.radians(t[0][1][3]))*t[0][1][2]*.38, t[0][1][2]*.52, t[0][1][2]*.52, t[0][1][3]) for t in TT[1:]]
    for k in (4, 3, 2, 1, 0): a, g = tube(k, TT[k][0], 0, nl[k], .34, TT[k][1]); df += a; o += g
    o += f'<g fill="none" stroke="{CR}" stroke-width="1.15" stroke-linecap="round" opacity=".55"><path d="M212 92Q232 85 252 92M210 99Q232 92 254 99M141 72Q152 68 163 71M105 100Q114 95 124 97M71 132Q80 127 89 128M42 168Q50 163 58 163M126 560Q176 578 226 556M130 572Q178 588 222 568"/></g>'
    return df, f'<g transform="translate(303 0) scale(-1 1)"><g mask="url(#lm)">{o}</g></g>'
LEG = 'M392 -30C400 60 394 118 352 150'
def body(B, edge, ex, i):
    df = f'<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{Bb}"/><stop offset=".45" stop-color="{A}"/><stop offset=".8" stop-color="{A}"/><stop offset="1" stop-color="{Bb}"/></linearGradient><clipPath id="c"><path d="{B}"/></clipPath><linearGradient id="lg" x1="0" y1="14" x2="0" y2="96" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="lm" maskUnits="userSpaceOnUse" x="-50" y="-50" width="800" height="500"><rect x="-50" y="-50" width="800" height="500" fill="url(#lg)"/></mask>'
    return df, f'<path d="{B}" fill="url(#g)"/><g clip-path="url(#c)">{ex}<path d="{edge}" fill="none" stroke="{SH}" stroke-width="20" opacity=".5" filter="url(#s)"/></g><path d="{edge}" fill="none" stroke="{LN}" stroke-width="1.8" stroke-linejoin="round"/>'
def inner():
    e1 = LEG + 'C300 188 236 214 176 238C146 250 122 254 98 258C62 260 24 278 20 314C18 340 38 353 66 353C92 354 104 344 122 348C150 364 204 366 236 352C290 326 352 314 414 332C464 350 520 366 568 362C620 358 646 330 642 290C638 250 604 222 598 172C592 112 596 60 598 -30'
    B = e1 + 'Z'
    ex = E(480, 190, 34, 30, HI, 1, 0, 't') + f'<path d="M452 206C462 232 502 236 516 206" fill="none" stroke="{SH}" stroke-width="9" opacity=".5" filter="url(#s)"/>' + E(330, 322, 110, 26, SH, .5, -4) + E(180, 318, 58, 30, HI, .9) + E(58, 316, 32, 26, HI, .95, 0, 't') + E(570, 300, 46, 40, HI, .9) + E(330, 224, 120, 22, HI, .6, -28) + f'<path d="M560 60C556 130 560 180 584 226" fill="none" stroke="{SH}" stroke-width="12" opacity=".35" filter="url(#s)"/><path d="M118 262C104 284 104 318 118 346" fill="none" stroke="{SH}" stroke-width="9" opacity=".34" filter="url(#s)"/><path d="M400 130C420 180 440 240 420 300" fill="none" stroke="{SH}" stroke-width="10" opacity=".16" filter="url(#b)"/>'
    df, o = body(B, e1, ex, 0)
    sh = f'<path d="{B}" fill="{SH}" opacity=".24" filter="url(#d)" transform="translate(0 12)"/>'
    o += f'<path d="M27 288C32 272 52 263 72 264C70 276 56 286 38 292C32 293 28 292 27 288Z" fill="#F9DDD2" stroke="{LN}" stroke-width="1.2"/><path d="M27 288C28 282 32 277 36 274C36 282 36 288 38 292C32 293 28 292 27 288Z" fill="#FFF8F3"/>'
    o += f'<g fill="none" stroke="{CR}" stroke-width="1.2" stroke-linecap="round" opacity=".6"><path d="M92 270Q86 278 86 288M99 268Q93 277 93 290M540 344Q588 346 616 322M612 214Q604 206 602 196"/></g>'
    return df, f'<g mask="url(#lm)">{sh}{o}</g>'
def outer():
    e1 = LEG + 'C306 186 266 212 232 233C218 241 208 247 196 251'
    e2 = 'M176 350C214 364 270 350 340 350C410 350 480 366 560 363C616 360 646 332 642 292C638 250 604 222 598 172C592 112 596 60 598 -30'
    B = LEG + 'C306 186 266 212 232 233C218 241 208 247 196 251C176 262 164 280 160 300C156 326 160 344 176 350C214 364 270 350 340 350C410 350 480 366 560 363C616 360 646 332 642 292C638 250 604 222 598 172C592 112 596 60 598 -30Z'
    ex = E(476, 214, 30, 30, HI, 1, 0, 't') + f'<path d="M448 226C456 256 498 262 510 230" fill="none" stroke="{SH}" stroke-width="9" opacity=".5" filter="url(#s)"/>' + E(330, 322, 120, 20, SH, .3, 0) + E(236, 318, 44, 26, HI, .85) + E(570, 304, 46, 40, HI, .9) + E(340, 236, 120, 24, HI, .65, -28) + f'<path d="M560 60C556 130 560 180 584 226" fill="none" stroke="{SH}" stroke-width="12" opacity=".35" filter="url(#s)"/>'
    df, o = body(B, e1 + 'M' + e2[1:], ex, 0)
    TT = [T(206, 277, 22, 324, 28, 25), T(212, 284, 52, 332, 20, 20), T(214, 282, 82, 337, 18, 18), T(222, 296, 110, 340, 16.5, 17), T(232, 316, 134, 342, 16, 18)]
    sh = f'<path d="{B}{"".join(t[0][0] for t in TT)}" fill="{SH}" opacity=".24" filter="url(#d)" transform="translate(0 12)"/>'; q = ''
    for k in range(5):
        x, y, r, an = TT[k][0][1][:4]; a = math.radians(an-90); px, py = math.sin(a), -math.cos(a) # הצד העליון של האצבע
        if py > 0: px, py = -px, -py
        ux, uy = math.cos(a), math.sin(a); n = nail(x+ux*r*.62+px*r*.42, y+uy*r*.62+py*r*.42, r*.36, r*.46, an-14)
        d, g = tube(k, TT[k][0], 0, n, .5, TT[k][1]); df += d; q += g
    o = ''.join(f'<path d="{x[0][0]}" fill="{A}"/>' for x in TT[:1]) + o + q + f'<g fill="none" stroke="{CR}" stroke-width="1.2" stroke-linecap="round" opacity=".6"><path d="M540 344Q588 346 616 322M612 214Q604 206 602 196"/></g>'
    return df, f'<g transform="translate(680 0) scale(-1 1)"><g mask="url(#lm)">{sh}{o}</g></g>'
if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('CHROME'))
        for n, fn, w, h in (('top', top, 303, 740), ('in', inner, 680, 390), ('out', outer, 680, 390)):
            d, g = fn(); W, H = w+28, h+28 if n != 'top' else h
            pg = b.new_page(viewport=dict(width=W, height=H), device_scale_factor=3 if n == 'top' else 2)
            pg.set_content(f'<!doctype html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="-14 -14 {W} {H}" style="display:block"><defs>{F}{d}</defs>{g}</svg>')
            Image.open(io.BytesIO(pg.screenshot(omit_background=True))).save(os.path.join(here, f'img/charts/foot_{n}.webp'), quality=86, method=6); print(n, W, H)
