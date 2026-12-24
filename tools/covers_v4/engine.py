import sys,re,json,lib,inspect,random
from fig import *
import fig as FG
K=[None];IDX={};OV={};PATCH=[];CACHE={};MISS=[]
def cur(k): K[0]=k;IDX[k]=0;return k
FA=lambda t,**k:dict(k,t=t)
def F(look='suit',c='#1E2433',po='stand',**k): return dict(k,t='f',look=look,c=c,po=po)
def S(look='suit',c='#1E2433',po='stand',**k): return dict(k,t='p',look=look,c=c,po=po)
def B(look='suit',c='#1E2433',po='stand',**k): return dict(k,t='f',look=look,c=c,po=po,view='b')
def draw(sp,d):
    sp=dict(sp);t=sp.pop('t');x=sp.pop('x',d['x'])+sp.pop('dx',0);y=sp.pop('y',d['y'])+sp.pop('dy',0);h=sp.pop('h',d['h'])
    sp.setdefault('side',d.get('side',1));sp.setdefault('rim',d.get('rim') or '#FFE9C8')
    if d.get('r') and 'r' not in sp: sp['r']=d['r']
    key=(K[0],t,h,repr(sorted(sp.items(),key=lambda z:z[0])))
    if key in CACHE: return f'<use href="#{CACHE[key]}" x="{x:g}" y="{y:g}"/>'
    s=(fig if t=='f' else pfig)(0,0,h,**sp)
    i=lib.nid('gU');CACHE[key]=i
    return G(f'translate({x:g} {y:g})',f'<g id="{i}">{s}</g>')
def mk(n):
    o=getattr(lib,n);sg=inspect.signature(o)
    def f(*a,**k):
        d=dict(sg.bind(*a,**k).arguments);kk=K[0];i=IDX.get(kk,0);IDX[kk]=i+1
        if kk in OV and i<len(OV[kk]):
            sp=OV[kk][i]
            if sp=='keep': return o(*a,**k)
            if not sp: return ''
            return ''.join(draw(z,d) for z in sp) if isinstance(sp,list) else draw(sp,d)
        if kk in OV: MISS.append((kk,i))
        return o(*a,**k)
    return f
CUT=[];DONE=set()
def cut(k,a,b,new=''): CUT.append((k,a,b,new))
def run_all(out):
    for n in('man','woman','run','climber','sit'): setattr(lib,n,mk(n))
    lib.save=lambda *a,**k:None;used=set()
    for f in['b%d'%i for i in range(1,8)]+['c%d'%i for i in range(1,6)]+['d1']:
        t=open(f'/tmp/nv/{f}.py').read()
        if f=='b6': t='\n'.join(x for x in t.split('\n') if not re.match(r"(old=|a=old|put\('vh11')",x))
        for i,(ff,a,b) in enumerate(PATCH):
            if ff==f: assert t.count(a)>=1,(f,a[:80]);t=t.replace(a,b);used.add(i)
        ps=re.split(r"(?m)^(?=put\(')",t)
        for q in range(1,len(ps)):
            for n,(k,a,b,new) in enumerate(CUT):
                if ps[q][5:9]==k:
                    x=ps[q].find(a)
                    if x<0: print('??',k,'DEBUT',a[:70]);DONE.add(n);continue
                    y=x if b==a else ps[q].find(b,x+len(a))
                    if y<0: print('??',k,'FIN',b[:70]);DONE.add(n);continue
                    ps[q]=ps[q][:x]+new+ps[q][y+len(b):];DONE.add(n)
        t=''.join(ps)
        t=re.sub(r"\bput\('(\w+)'",r"put(cur('\1')",t)
        g=dict(vars(FG));g.update({'__name__':f,'cur':cur,'F':F,'S':S,'B':B,'draw':lambda sp,**d:draw(sp,dict(dict(x=0,y=0,h=100),**d))})
        exec(compile(t,f,'exec'),g)
    for n,c in enumerate(CUT):
        if n not in DONE: print('COUPE NON FAITE',c[0],c[1][:50])
    O=lib.OUT if hasattr(lib,'OUT') else None
    return O
