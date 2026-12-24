import json,re,sys
from ov import *
import cuts
import engine
O=run_all(None)
try:
    import neuf;O.update(lib.OUT)
except ImportError: pass
G0=json.load(open('/home/claude/opsis-media/data/covers.json')) if 0 else json.load(open('/tmp/cx/avant.json'))
src=open('/tmp/nv/merge.py').read();DK=eval(re.search(r'DK=(dict\(.*?\))\n',src)[1])
import xml.dom.minidom as X
new={}
KEYS=(set(OV)|set(cuts.KEYS)|{'es30','im27'})-{'es05','ar04','ev23','fa18','pt07','pt34','di21'}
for k in sorted(KEYS):
    if k not in O: print('absent',k);continue
    s=O[k];seen=set()
    def dd(q):
        if q[2] in seen: return ''
        seen.add(q[2]);return q[0]
    s=re.sub(r'<(linearGradient|radialGradient|clipPath) id="([^"]+)".*?</\1>',dd,s)
    ids=list(dict.fromkeys(re.findall(r'\bid="([^"]+)"',s)));m={x:'gA%d'%i for i,x in enumerate(ids)}
    s=re.sub(r'\bid="([^"]+)"',lambda q:f'id="{m[q[1]]}"',s);s=re.sub(r'url\(#([^)]+)\)',lambda q:f'url(#{m[q[1]]})',s);s=re.sub(r'href="#([^"]+)"',lambda q:f'href="#{m[q[1]]}"',s)
    if k in DK:
        y,o=DK[k];c=re.findall(r'stop-color="([^"]+)"',s)[1]
        s=s[:-6]+f'<linearGradient id="gDK" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset=".3" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity=".95"/></linearGradient><path d="M0 {y} H200 V300 H0Z" fill="url(#gDK)"/></svg>'
    s=re.sub(r'(\d\.\d)0+(?=\D)',r'\1',s)
    X.parseString(s);ids=re.findall(r'\bid="([^"]+)"',s);assert len(ids)==len(set(ids)),(k,)
    for u in re.findall(r'(?:url\(#|href="#)([^)"]+)',s): assert u in ids,(k,u)
    new[k]=s
json.dump(new,open('/tmp/nv/new_all.json','w'),ensure_ascii=False)
print(len(new),sum(map(len,new.values())),'manques',engine.MISS[:20]);print(' '.join(new))
