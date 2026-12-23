import json,re
C={}
for i in range(1,8): C.update(json.load(open(f'/tmp/nc/b{i}.json')))
for i in range(1,6): C.update(json.load(open(f'/tmp/nc/c{i}.json')))
S=json.load(open('/tmp/nc/new.json'))
for k,s in S.items():
    ids=re.findall(r'\bid="([^"]+)"',s);m={x:'gC%d'%i for i,x in enumerate(ids)};assert len(set(ids))==len(ids)
    s=re.sub(r'\bid="([^"]+)"',lambda q:f'id="{m[q[1]]}"',s);s=re.sub(r'url\(#([^)]+)\)',lambda q:f'url(#{m[q[1]]})',s);s=re.sub(r'href="#([^"]+)"',lambda q:f'href="#{m[q[1]]}"',s);C[k]=s
todo=set(json.load(open('/tmp/nc/todo.json')))|set(json.load(open('/tmp/nc/todo2.json')))|set(S);assert todo==set(C)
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
    C[k]=s;X.parseString(s)
    ids=re.findall(r'\bid="([^"]+)"',s);assert len(ids)==len(set(ids)),(k,ids)
    for u in re.findall(r'(?:url\(#|href="#)([^)"]+)',s): assert u in ids,(k,u)
json.dump(C,open('/tmp/nc/all.json','w'),ensure_ascii=False)
print(len(C),sum(len(v) for v in C.values()))
json.dump({k:C[k] for k in('ev28','pn25','im10','pt15','pt03','es15','sc03','vh11','sp08','pt36')},open('/tmp/nc/t.json','w'))
