import json,re
DK=dict(sv01=(166,.72),sv07=(168,.72),sv15=(172,.72),sv09=(190,.7),sv20=(190,.65),vc06=(190,.75),ar07=(190,.65),ex10=(166,.65),es02=(190,.6),ex23=(196,.7),sc12=(196,.65),sv08=(196,.6),di23=(196,.6),ev06=(172,.6),sc01=(196,.8),lc05=(198,.75))
C={}
for i in range(1,8): C.update(json.load(open(f'/tmp/nc/b{i}.json')))
for i in range(1,6): C.update(json.load(open(f'/tmp/nc/c{i}.json')))
C.update(json.load(open('/tmp/nc/d1.json')))
N=json.load(open('/tmp/nc/d1.json'))
S=json.load(open('/tmp/nc/new.json'))
for k,s in S.items():
    ids=re.findall(r'\bid="([^"]+)"',s);m={x:'gC%d'%i for i,x in enumerate(ids)};assert len(set(ids))==len(ids)
    s=re.sub(r'\bid="([^"]+)"',lambda q:f'id="{m[q[1]]}"',s);s=re.sub(r'url\(#([^)]+)\)',lambda q:f'url(#{m[q[1]]})',s);s=re.sub(r'href="#([^"]+)"',lambda q:f'href="#{m[q[1]]}"',s);C[k]=s
todo=set(json.load(open('/tmp/nc/todo.json')))|set(json.load(open('/tmp/nc/todo2.json')))|set(N)|set(S);assert todo==set(C)
import xml.dom.minidom as X
for k,s in C.items():
    seen=set()
    def dd(q):
        if q[2] in seen: return ''
        seen.add(q[2]);return q[0]
    s=re.sub(r'<(linearGradient|radialGradient|clipPath) id="([^"]+)".*?</\1>',dd,s)
    if k not in('vh11','vh01','vh17'):   # numéros courts, propres à chaque couverture
        ids=list(dict.fromkeys(re.findall(r'\bid="([^"]+)"',s)));m={x:'gA%d'%i for i,x in enumerate(ids)}
        s=re.sub(r'\bid="([^"]+)"',lambda q:f'id="{m[q[1]]}"',s);s=re.sub(r'url\(#([^)]+)\)',lambda q:f'url(#{m[q[1]]})',s);s=re.sub(r'href="#([^"]+)"',lambda q:f'href="#{m[q[1]]}"',s)
    if k in DK:   # titre clair sur fond clair : on assombrit le bas
        y,o=DK[k];c=re.findall(r'stop-color="([^"]+)"',s)[1]
        s=s[:-6]+f'<linearGradient id="gDK" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset=".3" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity=".95"/></linearGradient><path d="M0 {y} H200 V300 H0Z" fill="url(#gDK)"/></svg>'
    C[k]=s;X.parseString(s)
    ids=re.findall(r'\bid="([^"]+)"',s);assert len(ids)==len(set(ids)),(k,ids)
    for u in re.findall(r'(?:url\(#|href="#)([^)"]+)',s): assert u in ids,(k,u)
json.dump(C,open('/tmp/nc/all.json','w'),ensure_ascii=False)
print(len(C),sum(len(v) for v in C.values()))
json.dump({k:C[k] for k in('ev28','pn25','im10','pt15','pt03','es15','sc03','vh11','sp08','pt36')},open('/tmp/nc/t.json','w'))
