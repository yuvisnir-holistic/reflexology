#!/usr/bin/env python3
"""ציור כף הרגל של כתר. מצויר כאן מאפס, ולא מועתק מתמונה.
יוצר את img/charts/foot_art.webp (הציור עצמו, מוצלל) ואת keter-foot.json (אזורי האיברים, הבהונות והתוויות).
כף רגל ימין מוגדרת בקואורדינטות משלה, והשמאלית היא היפוך שלה. להזזת איבר: לשנות את המספרים שלו ב־regs, ואז
    CHROME=/usr/bin/google-chrome python3 make-keter-foot.py && CHROME=/usr/bin/google-chrome python3 make-keter-data.py"""
import base64, io, json, math, os, re
here = os.path.dirname(os.path.abspath(__file__))
def toe(bx,by,tx,ty,r,b):
    a=math.atan2(ty-by,tx-bx); L=math.hypot(tx-bx,ty-by); ux,uy=math.cos(a),math.sin(a); vx,vy=-uy,ux
    P=lambda l,w:f'{bx+ux*l+vx*w:.1f} {by+uy*l+vy*w:.1f}'
    n=r*.74
    return (f'M{P(-14,b)}C{P(L*.16,b*.98)} {P(L*.26,n)} {P(L*.40,n)}C{P(L*.50,n)} {P(L*.54,r)} {P(L-r*1.05,r)}'
            f'C{P(L-r*.28,r)} {P(L,r*.6)} {P(L,0)}C{P(L,-r*.6)} {P(L-r*.28,-r)} {P(L-r*1.05,-r)}C{P(L*.54,-r)} {P(L*.50,-n)} {P(L*.40,-n)}C{P(L*.26,-n)} {P(L*.16,-b*.98)} {P(-14,-b)}Z'), (bx+ux*(L-r*1.05),by+uy*(L-r*1.05),r,math.degrees(a)+90,P(L*.42,n*.9),P(L*.42,-n*.9),P(L*.36,0))
PAL={'warm':dict(a='#FBE6D9',b='#F3CDB9',hi='#FFF4EC',sh='#D8937A',ln='#B77862',cr='#C68871'),'teal':dict(a='#EAF5F5',b='#D3E8E8',hi='#FFFFFF',sh='#86B6B8',ln='#7FAFB3',cr='#8FBABD')}
SOLE="M277 156C292 178 302 214 298 256C294 306 268 346 260 402C253 456 263 512 269 566C277 640 240 703 180 704C120 704 88 654 84 592C80 532 64 474 50 414C35 350 21 300 29 250C33 222 46 205 64 194C108 168 156 143 200 136C228 130 256 136 277 156Z"
EDGE="M279 146C280 160 289 176 294 200C300 222 301 236 298 256C294 306 268 346 260 402C253 456 263 512 269 566C277 640 240 703 180 704C120 704 88 654 84 592C80 532 64 474 50 414C35 350 21 300 29 250C32 230 38 216 48 206"
BIG="M192 190C194 146 178 116 176 74C174 30 200 3 233 3C267 3 289 32 287 74C286 106 276 126 279 156C270 186 206 200 192 190Z"
BIGE="M193 137C190 118 178 104 176 74C174 30 200 3 233 3C267 3 289 32 287 74C286 106 277 124 279 148"
T=[toe(161,168,142,20,26.5,22),toe(123,184,98,54,24,20.5),toe(88,201,61,92,22,19),toe(56,226,32,138,20,17.5)]
def defs(p,i):
    c=PAL[p]
    return f'''<linearGradient id="g{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c['b']}"/><stop offset=".34" stop-color="{c['a']}"/><stop offset=".66" stop-color="{c['a']}"/><stop offset="1" stop-color="{c['b']}"/></linearGradient>
<filter id="b{i}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="13"/></filter><filter id="t{i}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="7"/></filter><filter id="s{i}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5.5"/></filter><filter id="d{i}" x="-20%" y="-10%" width="140%" height="125%"><feGaussianBlur stdDeviation="9"/></filter><radialGradient id="r{i}" cx=".45" cy=".36" r=".64"><stop offset="0" stop-color="{c['hi']}"/><stop offset=".55" stop-color="{c['a']}"/><stop offset="1" stop-color="{c['b']}"/></radialGradient><clipPath id="c{i}"><path d="{SOLE}"/></clipPath><clipPath id="cb{i}"><path d="{BIG}"/></clipPath>'''+''.join(f'<clipPath id="ct{i}{k}"><path d="{x[0]}"/></clipPath>' for k,x in enumerate(T))
def foot(p,i):
    c=PAL[p]; E=lambda x,y,a,b,f,o,r=0,fl='b':f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{f}" opacity="{o}" filter="url(#{fl}{i})" transform="rotate({r:.1f} {x:.1f} {y:.1f})"/>'
    ALL=SOLE+BIG+''.join(x[0] for x in T)
    o=f'<path d="{ALL}" fill="{c["sh"]}" opacity=".26" filter="url(#d{i})" transform="translate(4 12)"/>'
    for k in (3,2,1,0):
        d,(x,y,rr,an,l,q,m)=T[k]
        o+=f'<path d="{d}" fill="{c["b"]}"/><g clip-path="url(#ct{i}{k})"><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rr*1.05:.1f}" ry="{rr*1.28:.1f}" transform="rotate({an:.1f} {x:.1f} {y:.1f})" fill="url(#r{i})"/><path d="{d}" fill="none" stroke="{c["sh"]}" stroke-width="9" opacity=".42" filter="url(#s{i})"/></g><path d="{d}" fill="none" stroke="{c["ln"]}" stroke-width="1.6"/>'
    o+=f'<path d="{BIG}" fill="{c["b"]}"/><g clip-path="url(#cb{i})"><ellipse cx="232" cy="68" rx="56" ry="70" fill="url(#r{i})"/><path d="{BIGE}" fill="none" stroke="{c["sh"]}" stroke-width="15" opacity=".42" filter="url(#s{i})"/></g>'
    o+=f'<path d="{SOLE}" fill="url(#g{i})"/><g clip-path="url(#c{i})">'
    o+=E(264,428,70,146,c['sh'],.36)+E(160,455,56,76,c['sh'],.10)
    o+=E(240,236,44,52,c['hi'],.9)+E(122,254,64,40,c['hi'],.75,-24)+E(180,630,54,46,c['hi'],.9)+E(98,430,24,96,c['hi'],.5,-12)
    o+=f'<path d="{EDGE}" fill="none" stroke="{c["sh"]}" stroke-width="19" opacity=".5" filter="url(#s{i})"/>'
    o+=f'<path d="M198 298C178 258 180 224 194 188M56 318C108 292 160 306 206 312C240 316 268 306 292 288" fill="none" stroke="{c["sh"]}" stroke-width="8" opacity=".22" filter="url(#s{i})"/></g>'
    # הקפל שבין הבהונות לכרית: רך ליד הבוהן הגדולה, מודגש יותר ליד הקטנות
    o+=f'<g clip-path="url(#cb{i})"><path d="M192 140C222 130 250 138 272 160" fill="none" stroke="{c["sh"]}" stroke-width="10" opacity=".34" filter="url(#s{i})"/></g><path d="M44 210C56 198 60 196 64 194C108 168 150 146 194 137" fill="none" stroke="{c["ln"]}" stroke-width="1.5" stroke-linecap="round" opacity=".85"/><path d="M194 137C214 133 236 134 254 143" fill="none" stroke="{c["cr"]}" stroke-width="1.2" stroke-linecap="round" opacity=".6"/>'
    o+=f'<path d="{BIGE}" fill="none" stroke="{c["ln"]}" stroke-width="1.7" stroke-linecap="round"/><path d="{EDGE}" fill="none" stroke="{c["ln"]}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
    cr=''.join(f'<path d="M{x[1][4]}Q{x[1][6]} {x[1][5]}"/>' for x in T)
    o+=f'<g fill="none" stroke="{c["cr"]}" stroke-width="1.15" stroke-linecap="round" opacity=".6"><path d="M202 112C216 121 246 121 266 111"/><path d="M56 326C82 310 110 307 134 313"/><path d="M252 334C238 342 224 344 208 342"/><path d="M228 374C226 412 228 442 232 476"/><path d="M214 394C213 418 214 438 216 454"/><path d="M106 648C136 672 214 674 246 646"/></g>'
    return o
S=lambda k:f'fill="{k}"'
# צבעים: [מפתח]=צבע
C=dict(lung='#BFDCEA',hea='#E79A84',thy='#E9C98A',sto='#F1CFA2',liv='#CF9B7E',gal='#A3C593',spl='#BFA8D6',pan='#EBCB86',kid='#B98570',adr='#E5BE6A',smi='#F3D6C6',col='#E0B09A',bla='#EADB96',ute='#E3AFC0',ova='#D9B6DE',brain='#D9C6E0',eye='#A9CDE8',ear='#A8D3BE',sin='#DCE9C4',bone='#FBF6E9',air='#A9C9D8',eso='#EBC79C',sol='#F0C94F',jnt='#C9D9B4',leg='#D8CDB6')
def regs(L,sex):
    R=[]; a=lambda k,o,l,s,t=None:R.append((k,o,l,s,t))
    el=lambda x,y,rx,ry,r=0:f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"'+(f' transform="rotate({r} {x} {y})"' if r else '')+'/>'
    pt=lambda d:f'<path d="{d}"/>'; line=lambda d,w:f'<path class="o" d="{d}" style="stroke-width:{w+2.2}"/><path class="i" d="{d}" style="stroke-width:{w}"/>'
    for k,t in enumerate(T):
        x,y,r,an=t[1][:4]; a('sin','אף','סינוסים',el(round(x,1),round(y-1,1),round(r*.74,1),round(r*.86,1),round(an,1)))
    def neck(t,f1,f2,w):
        q=t; return q
    N=[(154.5,113,17,12,-8),(115,135,15.5,11.5,-11),(79,159,14.2,11,-13),(47,192,12.6,10,-15)]
    for k,(x,y,rx,ry,r) in enumerate(N): a('eye' if k<2 else 'ear','עיניים' if k<2 else 'אוזניים','עיניים' if k<2 else 'אוזניים',el(x,y,rx,ry,r))
    a('brain','האצטרובל (בלוטת האצטרובל)','אצטרובל',pt('M203 24C212 8 252 8 262 24C250 34 216 34 203 24Z'))
    a('brain','היפותלמוס','היפותלמוס',el(190,54,8,17,6)); a('sin','אף','אף',el(275,56,7.5,16,-4)); a('ute','לשון ופה (חוש הטעם)','פה',el(275,88,6.5,11,6))
    a('spl','היפופיזה (בלוטת יותרת המוח)','היפופיזה',el(231,66,12,12)); a('brain','מוח','מוח',pt('M202 104C214 94 250 94 262 103C260 118 250 122 232 122C214 122 204 118 202 104Z'))
    a('thy','בלוטת התריס והפאראתריס','תריס',el(234,146,33,10.5,-2)); a('sol','עצב הוואגוס','ואגוס',el(191,138,6,13,-6))
    a('lung','ריאות','ריאות',pt('M118 200C146 190 164 194 169 214C175 240 175 264 168 280C158 296 100 306 82 296C66 286 66 250 76 232C84 216 98 206 118 200Z'),(120,250))
    a('hea','הלב','לב',pt('M234 180C257 178 267 198 268 232C269 262 257 288 235 289C213 289 205 262 206 232C207 200 214 182 234 180Z'),(237,264))
    a('thy','בלוטת התימוס (עוטף הלב-תימוס)','תימוס',pt('M272 184C284 196 290 214 291 234C291 252 287 268 280 282C270 272 274 254 275 232C275 212 268 196 272 184Z'))
    a('air','קנה הנשימה','קנה הנשימה',line('M182 188C184 214 182 236 178 262',7)); a('eso','ושט','לוע וושט',line('M193 176C192 210 196 262 206 308',7))
    a('sol','מקלעת השמש','מקלעת השמש',pt('M180 290L185.6 303.3L200 304.5L189 314L192.4 328L180 320.4L167.6 328L171 314L160 304.5L174.4 303.3Z'))
    a('dia','הסרעפת','סרעפת',f'<path class="h" d="M36 328C86 298 140 304 178 312C218 320 262 308 290 288" style="stroke-width:13"/><path class="ds" d="M36 328C86 298 140 304 178 312C218 320 262 308 290 288"/>')
    if not L:
        a('sto','קיבה','קיבה',pt('M206 322C232 326 262 318 281 304C276 326 270 338 266 350C246 354 220 352 208 344C202 338 202 328 206 322Z'),(240,342))
        a('liv','כבד','כבד',pt('M54 340C92 318 146 318 190 328C198 350 190 372 180 392C146 402 104 404 76 396C62 380 56 360 54 340Z'),(118,362)); a('gal','כיס המרה','כיס מרה',el(92,383,10,9))
        a('pan','לבלב ותריסריון','לבלב',pt('M206 386C224 384 244 384 258 384C257 394 256 400 256 405C240 407 218 407 208 403C202 398 202 390 206 386Z'))
    else:
        a('sto','קיבה','קיבה',pt('M150 326C190 330 250 326 281 304C276 326 270 338 266 350C240 362 184 364 158 350C146 344 144 332 150 326Z'),(212,346))
        a('spl','הטחול','טחול',el(96,362,29,37,-10),(96,367))
        a('pan','לבלב ותריסריון','לבלב',pt('M146 372C176 380 226 384 258 384C257 394 256 400 256 405C222 410 168 404 142 390C136 382 138 374 146 372Z'))
    a('eso','לבלב ותריסריון','תריסריון',pt('M212 358C230 360 248 360 263 357C261 366 260 372 259 378C242 380 222 380 212 376C206 370 206 362 212 358Z'))
    if not L: a('col','המעי הגס','מעי גס',line('M110 540C104 506 92 470 90 442C90 424 104 420 124 420L246 420',17)); a('jnt','התוספתן (אפנדיקס)','תוספתן',el(114,560,7,12,-10))
    else: a('col','המעי הגס','מעי גס',line('M246 420L124 420C104 420 90 424 90 442C92 470 104 506 112 536C120 562 146 560 158 542C170 524 196 530 214 544L244 556',17))
    a('smi','מעי דק','מעי דק',f'<circle cx="164" cy="478" r="34"/><path class="sp" d="M164 478c3 -6 11 -2 10 5c-1 9 -14 12 -20 4c-8 -10 0 -25 13 -25c17 0 25 18 18 32c-8 15 -30 17 -40 4"/>')
    a('kid','כליות','כליה',pt('M170 392C182 392 186 406 182 420C178 434 164 438 158 428C152 416 158 392 170 392Z')); a('adr','בלוטת האדרנל','אדרנל',el(170,384,9.5,7.5))
    a('bla','כליות','שופכן',line('M172 434C190 456 210 484 230 512',4.5)); a('bla','שלפוחית השתן','שלפוחית',pt('M232 500C244 496 254 498 261 502C264 516 266 528 267 538C256 546 238 544 230 532C224 520 226 506 232 500Z'))
    if sex=='f': a('ute','רחם','רחם',pt('M238 458C246 454 252 455 257 457C257 470 258 482 260 492C250 492 238 490 234 482C231 472 232 462 238 458Z')); a('ute','שחלות','חצוצרה',line('M196 578C212 566 232 560 254 562',4)); a('ova','שחלות','שחלה',el(174,592,24,22),(174,597))
    else: a('jnt','אשכים וערמונית','ערמונית',pt('M238 458C246 454 252 455 257 457C257 470 258 482 260 492C250 492 238 490 234 482C231 472 232 462 238 458Z')); a('ute','אשכים וערמונית','צינור הזרע',line('M196 578C212 566 232 560 254 562',4)); a('ova','אשכים וערמונית','אשך',el(174,592,24,22),(174,597))
    a('col','המעי הגס','פי הטבעת',el(252,586,7,11,-4))
    a('jnt','כתפיים','כתף',el(49,262,15,20,6)); a('leg','גב עליון','בית השחי ושכמה',el(47,304,11,13)); a('jnt','ידיים וזרועות','יד',pt('M43 336C48 334 51 338 52 344C56 366 62 386 66 404C64 410 58 408 56 402C50 380 44 358 43 336Z')); a('leg','מרפקים','מרפק וברך',el(67,436,7.5,21,-12))
    a('leg','ירכיים','רגל',pt('M85 540C91 540 94 548 95 560C97 580 99 600 104 618C98 622 94 614 92 604C87 584 84 560 85 540Z'))
    a('jnt','ירכיים','מפרק הירך',pt('M94 634C132 656 226 658 266 628C264 640 260 650 254 660C218 676 138 676 104 660C100 652 96 644 94 634Z'),(180,663)); a('leg','אגן','רצפת האגן',pt('M108 667C142 682 214 682 249 667C238 682 224 692 206 698C186 702 166 700 150 696C132 690 118 680 108 667Z'))
    # עמוד השדרה לאורך הצד הפנימי
    a('bone','עמוד השדרה','עמוד השדרה','<path class="o" d="M280 120C278 144 281 160 288 180C299 212 298 258 286 294C272 334 261 370 256 410C253 460 260 510 265 556C269 582 268 602 263 620" style="stroke-width:7.4"/><path class="v" d="M280 120C278 144 281 160 288 180C299 212 298 258 286 294C272 334 261 370 256 410C253 460 260 510 265 556C269 582 268 602 263 620"/>')
    return R

GR=dict(zip('אצטרובל היפותלמוס היפופיזה מוח אף פה סינוסים עיניים אוזניים ואגוס תריס'.split(),[0]*11))
GR.update({k:1 for k in ('לב','תימוס','ריאות','קנה הנשימה','לוע וושט','מקלעת השמש','סרעפת')})
GR.update({k:3 for k in ('שלפוחית','רחם','שחלה','חצוצרה','ערמונית','אשך','צינור הזרע','פי הטבעת','מפרק הירך','רצפת האגן')})
GR.update({k:4 for k in ('כתף','בית השחי ושכמה','יד','מרפק וברך','רגל','עמוד השדרה')})
def ann(sex):
    W=1180; X0=150; X1=W-150; o=''; f=sex=='f'
    C=[('אצטרובל',(246,22)),('אף',(278,52)),('פה',(278,88)),('היפופיזה',(238,70)),('מוח',(255,112)),('תריס',(262,146)),('ואגוס',(193,132)),('לוע וושט',(194,186)),('קנה הנשימה',(182,226)),('תימוס',(284,232)),('מקלעת השמש',(184,308)),('סרעפת',(262,304)),('תריסריון',(255,368)),('לבלב',(250,394)),('אדרנל',(176,382)),('כליה',(180,410)),('שופכן',(202,473)),('מעי דק',(192,484)),('רחם' if f else 'ערמונית',(250,474)),('שלפוחית',(256,518)),('חצוצרה' if f else 'צינור הזרע',(238,562)),('פי הטבעת',(254,588)),('עמוד השדרה',(264,612)),('רצפת האגן',(215,686))]
    ys=[2+i*30.6 for i in range(len(C))]
    lab=lambda x,y,a,l:f'<g class="kz" data-l="{l}"><text x="{x:g}" y="{y:g}" text-anchor="{a}">{l}</text></g>'
    for (l,(x,y)),Y in zip(C,ys):
        w=len(l)*3.9+6
        for q,s in ((X0+x,1),(X1-x,-1)): o+=f'<path d="M{W/2-s*w:g} {Y+14:g}L{q:g} {y+14:g}"/>'
        o+=lab(W/2,Y+19,'middle',l)
    R=[('היפותלמוס',(189,48),4),('סינוסים',(101,72),46),('עיניים',(108,134),92),('אוזניים',(40,192),150),('כתף',(38,262),262),('בית השחי ושכמה',(38,304),304)]
    for L in (0,1):
        S=R+[('כיס מרה',(86,383),390) if not L else ('',(0,0),0),('יד',(50,362),348),('מרפק וברך',(62,436),436),('מעי גס',(100,500),490),('תוספתן',(108,560),540) if not L else ('',(0,0),0),('רגל',(92,590),590)]
        for l,(x,y),Y in S:
            if not l: continue
            q=X0+x if not L else X1-x; e=112 if not L else W-112
            for x2,y2 in {'עיניים':[(155,113)],'אוזניים':[(79,159)]}.get(l,[]): o+=f'<path d="M{e} {Y+14:g}L{X0+x2 if not L else X1-x2:g} {y2+14:g}"/>'
            o+=f'<path d="M{e} {Y+14:g}L{q:g} {y+14:g}"/>'+lab(e-4 if not L else e+4,Y+19,'end' if not L else 'start',l)
    return o
# חמישה קווי אורך, מהבהונות אל העקב
LN=['M236 8C250 120 262 200 254 300C246 420 246 560 236 716','M147 24C160 140 206 210 200 310C196 430 214 560 208 716','M104 60C112 160 158 220 152 320C150 430 182 560 180 716','M67 96C74 190 106 240 104 330C106 440 148 560 152 710','M37 142C40 210 58 260 60 340C66 450 114 570 126 690']
# עמוד השדרה לאורך הקשת הפנימית, מחולק ל־26: צוואר, גב, מותן, עצה וזנב
def spine():
    s='280 120 278 144 281 160 288 180 299 212 298 258 286 294 272 334 261 370 256 410 253 460 260 510 265 556 269 582 268 602 263 620'.split(); P=[(float(a),float(b)) for a,b in zip(s[::2],s[1::2])]; Q=[]
    for i in range(0,len(P)-1,3):
        a,b,c,d=P[i:i+4]
        for k in range(80): u=k/80; v=1-u; Q.append(tuple(v**3*a[j]+3*v*v*u*b[j]+3*v*u*u*c[j]+u**3*d[j] for j in (0,1)))
    Q.append(P[-1]); at=lambda y:min(Q,key=lambda q:abs(q[1]-y)); Y=[]
    for a,b,n in ((120,170,7),(170,362,12),(362,478,5),(478,586,1),(586,620,1)): Y+=[(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
    return ['M'+'L'.join(f'{q[0]:.1f} {q[1]:.1f}' for q in [at(a+.9)]+[q for q in Q[::6] if a+1<q[1]<b-1]+[at(b-.9)]) for a,b in Y]
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 740" width="330" height="740"><defs>{defs("warm","a")}</defs><g transform="translate(14 14)">{foot("warm","a")}</g></svg>'
    with sync_playwright() as p:
        g=p.chromium.launch(executable_path=os.environ.get('CHROME')).new_page(viewport=dict(width=330,height=740),device_scale_factor=3)
        g.set_content('<!doctype html><body style="margin:0;background:transparent">'+svg); im=Image.open(io.BytesIO(g.screenshot(omit_background=True)))
        J='(d=>{const s=document.querySelector("svg"),N="http://www.w3.org/2000/svg",p=document.createElementNS(N,"path"),g=document.createElementNS(N,"g");p.setAttribute("d",d[0]);g.innerHTML=d[1];s.append(p,g);const n=p.getTotalLength();let h=false;const q=s.createSVGPoint();for(const e of g.children){for(let i=0;i<=n&&!h;i+=3)for(const o of [-8,0,8]){const a=p.getPointAtLength(i);q.x=a.x+o;q.y=a.y;const T=e.transform.baseVal.consolidate();const r=T?q.matrixTransform(T.matrix.inverse()):q;if(e.isPointInFill(r)){h=true;break}}}p.remove();g.remove();return h})'
        hit=lambda s:[i+1 for i,d in enumerate(LN) if g.evaluate(J,[d,s])]
        rr=[(k,o,l,s,t,sx,L) for sx in 'fm' for L in (0,1) for k,o,l,s,t in regs(L,sx)]; memo={}
        for r in rr:
            if r[3] not in memo: memo[r[3]]=hit(r[3])
    im.save(os.path.join(here,'img/charts/foot_art.webp'),quality=86,method=6)
    out=dict(sp=spine(),ln=LN,clip=SOLE+BIG+''.join(t[0] for t in T), toes=[BIG]+[t[0] for t in T], sole=SOLE, img='img/charts/foot_art.webp', r=[], ann={s:ann(s) for s in 'fm'})
    seen={}
    for sx in 'fm':
        for L in (0,1):
            for k,o,l,s,t in regs(L,sx):
                key=(k,o,l,s); 
                if key in seen: seen[key]['w'].add(sx+'RL'[L])
                else: seen[key]=dict(k=k,o=o,l=l,s=s,t=t,z=memo[s],g=GR.get(l,2),c=C.get(k,''),w={sx+'RL'[L]})
    for v in seen.values(): v['w']=''.join(sorted(v['w'])); out['r'].append(v)
    out['r'].sort(key=lambda v:{'kid':1,'adr':2}.get(v['k'],0))  # הכליה והאדרנל מעל האיברים הגדולים, כדי שאפשר יהיה ללחוץ עליהם
    json.dump(out,open(os.path.join(here,'keter-foot.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    print(len(out['r']),os.path.getsize(os.path.join(here,'img/charts/foot_art.webp')),os.path.getsize(os.path.join(here,'keter-foot.json')))
