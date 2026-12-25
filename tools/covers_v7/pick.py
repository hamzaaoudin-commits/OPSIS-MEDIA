import json,re,sys,colorsys,difflib
sys.path[:0]=['/tmp/nv','/tmp/fz/v']
from obj import *
import sc0
from ob3 import CR
from ed import ed,split
sc0.O.clear()
A=json.load(open('/tmp/fz/v/all.json'));COL=json.load(open('/tmp/fz/v/col.json'))
ids=sum([open(f'/tmp/fz/q{i}').read().strip().split(',') for i in range(5)],[])
sh=lambda x,y,w:E(x,y,w,w*.2,'#000',.35)
def f(x,y,h,l='coat',c='#14151C',p='stand',v='b',**k): return sh(x,y,h*.16)+fig(x,y,h,l,c,p,view=v,**k)
def q(x,y,h,l='coat',c='#14151C',p='walk',m=1,**k): return sh(x,y,h*.18)+pfig(x,y,h,l,c,p,side=m,**k)
_z=[0]
def Z(s): # identifiants propres aux morceaux ajoutés
    m={}
    def g(x):
        if x not in m:_z[0]+=1;m[x]=f'zq{_z[0]}'
        return m[x]
    for i in set(re.findall(r'id="(\w+)"',s)): s=re.sub(r'(id="|url\(#|href="#)'+i+r'(["\)])',lambda t:t[1]+g(i)+t[2],s)
    return s
OUT={k:A[k+'~r'] for k in ids}
# ---- sol fini pour les 12 affiches que le report automatique n'avait pas pu compléter
tok=lambda s:re.findall(r'<[^>]*>|[^<]+',s)
for k in ['ar07','ev06','ex23','sc12','sv01','sv07','sv15','sv20','tm07','vc06','es02','di23']:
    a,b,o=tok(A[k+'~2']),tok(A[k+'~3']),tok(A[k+'~1'])
    for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if t=='replace' and i2-i1==1 and a[i1] in o:
            i=len(o)-1-o[::-1].index(a[i1]);o[i:i+1]=b[j1:j2]
    s=''.join(o)
    import xml.dom.minidom as md
    try: md.parseString(s);OUT[k]=s
    except Exception as e: print('sol',k,e)
# ---- étalonnage : plus de contraste, de couleur, bords sombres, lumière au centre
def gr(h,g=1.32,sa=1.3):
    r,gg,b=[int(h[i:i+2],16)/255 for i in(1,3,5)];hh,l,s=colorsys.rgb_to_hls(r,gg,b)
    l2=l**g if l<.86 else l-(.86-.86**g)*(1-l)/.14;s2=min(1,s*sa) if s>.05 else s
    return '#%02X%02X%02X'%tuple(round(c*255) for c in colorsys.hls_to_rgb(hh,l2,s2))
def grade(s,cx=.5,cy=.4,g=1.32,sa=1.3,c='#04050A',v=.72,r=.78):
    s=re.sub(r'#[0-9A-Fa-f]{6}\b',lambda m:gr(m[0],g,sa),s)
    d,u=rad((0,c,0),(.5,c,.05),(1,c,v),c=(cx,cy,r));e,w=lin((0,c,0),(1,c,.85))
    return s.replace('</svg>',Z(d+R(-2,-2,204,304,u)+e+R(-2,170,204,132,w))+'</svg>')
G5='es10 fa22 ev22 sc05 sc08 vc17 tm16 vh01 vh11 vh17 es29'.split()
for k in G5: OUT[k]=grade(A[k+'~5'])
def e(k,**a):
    for q_ in('ins',):
        if q_ in a:a[q_]=[(i,Z(x)) for i,x in a[q_]]
    if 'end' in a:a['end']=Z(a['end'])
    OUT[k]=ed(OUT[k],**a)
exec(open('/tmp/fz/v/edits.py').read())
for k,s in sc0.O.items(): OUT[k]=s
for k in COL:
    if k.endswith('~5'): OUT[k[:-2]]=grade(COL[k],g=1.25,v=.6)
for k,x in OUT.items():
    for n,i in enumerate(sorted({i for i in re.findall(r'\bid="([^"]+)"',x) if not re.fullmatch(r'[gz]\w\d*',i)})):
        x=re.sub(r'(id="|url\(#|href="#)'+re.escape(i)+r'(["\)])',lambda t:f'{t[1]}zk{n}{t[2]}',x)
    OUT[k]=x
json.dump(OUT,open('/tmp/fz/tout.json','w'),ensure_ascii=False)
import xml.dom.minidom as md
for k,s in OUT.items():
    try:md.parseString(s)
    except Exception as x:print('XML',k,x)
    d=re.findall(r' id="(\w+)"',s);u=set(re.findall(r'url\(#(\w+)\)',s))
    if len(d)!=len(set(d)) or u-set(d): print('ids',k,len(d)-len(set(d)),u-set(d))
print(len(OUT))
