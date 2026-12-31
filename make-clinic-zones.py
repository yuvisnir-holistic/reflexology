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
    for s,vs in per.items():
        if s-1>=len(titles): continue
        n=titles[s-1]
        if not n or len(n)>40: continue
        if not any(x['g'] for x in vs.values()): continue
        if not vs.get('sole') or not vs['sole']['g']: continue
        if (vs['sole']['b'] or [0])[0]>320: continue   # תרשים של שתי רגליים, והסימון על הרגל השנייה
        if n in Z and (not Z[n]['m'] or mir): continue
        Z[n]={'m':mir,'ch':k,'v':{v:x for v,x in vs.items() if x['g']}}
json.dump({'head':HEAD,'zones':Z},open('clinic-zones.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(Z), list(HEAD))
