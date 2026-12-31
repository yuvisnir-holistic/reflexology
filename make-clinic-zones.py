# יוצר את clinic-zones.json מתוך clinic-charts.json: לכל אזור בכף הרגל (שם השלב בתרשים) הצורות שלו בכל מבט,
# כדי שמערך שנבנה מהעקרונות יוצג כאנימציה מאותם ציורים. מריצים אחרי כל עדכון של clinic-charts.json.
import json,re,sys
src=sys.argv[1] if len(sys.argv)>1 else 'clinic-charts.json'
d=json.load(open(src))
Z={}; HEAD={}
def groups(svg):
    # מחזיר רשימת (step, inner) לכל <g class="t" data-s="..."> ברמה העליונה
    out=[]; i=0
    for m in re.finditer(r'<g class="t" data-s="([\d ]+)">',svg):
        st=m.end(); depth=1; j=st
        while depth:
            a=svg.find('<g',j); b=svg.find('</g>',j)
            if a!=-1 and a<b: depth+=1; j=a+2
            else: depth-=1; j=b+4
        out.append((m.group(1).split(), svg[st:j-4]))
    return out
def clean(t):
    t=re.sub(r'<[^>]+>','',t).strip().rstrip('.').strip()
    return t
def x0(e):
    m=re.search(r' cx="(-?[\d.]+)"| d="M ?(-?[\d.]+)| x1?="(-?[\d.]+)"',e); return float(next(g for g in m.groups() if g)) if m else 0
def left(e):
    # מזיז את הצורה מרגל שמאל שבתרשים אל רגל אחת. בנתיבים יש רק פקודות מוחלטות
    n=lambda v:f'{float(v)-337:g}'
    e=re.sub(r' (cx|x1|x2|x)="(-?[\d.]+)"',lambda m:f' {m[1]}="{n(m[2])}"',e)
    def path(m):
        i=[0]
        def q(t): i[0]+=1; return n(t[0]) if i[0]%2 else t[0]
        return ' d="'+re.sub(r'-?\d*\.?\d+',q,m[1])+'"'
    return re.sub(r' d="([^"]*)"',path,e)
def fit(vs,wide):
    # הציור במערך הוא של רגל אחת. תרשים של שתי רגליים: לוקחים את רגל ימין, ואיבר שקיים רק בשמאל עובר למבט "סוליה שמאל"
    o=vs['sole']
    if wide and o['g']:
        el=[e for g in o['g'] for e in re.findall(r'<[^/][^>]*/>',g)]; R=[e for e in el if x0(e)<=320]; L=[e for e in el if x0(e)>320]
        if R:
            o['g']=[''.join(R)]
            if o['b'] and o['b'][0]>320: o['b'][0]=640-o['b'][0]
        elif L:
            b=o['b']; vs['left']={'g':[''.join(map(left,L))],'b':[b[0]-337 if b[0]>320 else 303-b[0],b[1]] if b else None}; del vs['sole']; return
    if o['b']: o['b'][0]=min(o['b'][0],297.0)
for k,c in d.items():
    if not isinstance(c,dict) or not c.get('tf'): continue
    lis=re.findall(r'<li>(.*?)</li>',c.get('st',''),re.S)
    titles=[clean(re.search(r'<b>(.*?)</b>',l,re.S).group(1) if '<b>' in l else l.split('.')[0]) for l in lis]
    mir='matrix(-1' in re.search(r'<image[^>]*>',c['tf']).group(0)
    views={'sole':c['tf'], **(c.get('tv') or {})}
    if not mir and 'sole' not in HEAD:
        HEAD['sole']=re.match(r'(<svg[^>]*>\s*<image[^>]*/>)',c['tf']).group(1)
        ln=re.search(r'<g class="ln">.*?</g>',c['tf'],re.S); HEAD['ln']=ln.group(0) if ln else ''
    for v,svg in views.items():
        if v!='sole' and v not in HEAD and not mir: HEAD[v]=re.match(r'(<svg[^>]*>\s*<image[^>]*/>)',svg).group(1)
    per={}
    for v,svg in views.items():
        for ss,inner in groups(svg):
            if len(ss)!=1: continue
            s=int(ss[0])
            bd=re.search(r'<g class="bd"><circle cx="([\d.]+)" cy="([\d.]+)"',inner)
            e=per.setdefault(s,{}).setdefault(v,{'g':[], 'b':None})
            if bd: e['b']=[float(bd.group(1)),float(bd.group(2))]
            else: e['g'].append(inner)
    wide=float(re.search(r'viewBox="([^"]+)"',c['tf']).group(1).split()[2])>500
    for s,vs in per.items():
        if vs.get('sole') and not mir: fit(vs,wide)
        if s-1>=len(titles): continue
        n=titles[s-1]
        if not n or len(n)>40: continue
        if not any(x['g'] for x in vs.values()): continue
        if not (vs.get('sole') or vs.get('left') or {'g':0})['g']: continue
        if n in Z and (not Z[n]['m'] or mir): continue
        Z[n]={'m':mir,'ch':k,'v':{v:x for v,x in vs.items() if x['g']}}
json.dump({'head':HEAD,'zones':Z},open('clinic-zones.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(Z), list(HEAD))
