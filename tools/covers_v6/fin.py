import json,re,xml.etree.ElementTree as ET
from dec import *
SRC=json.load(open('/tmp/fz/base.json'));FL=json.load(open('/tmp/fz/floors.json'));NEW={}
ET.register_namespace('','http://www.w3.org/2000/svg')
def enf(s):
    """découpe les enfants directs du svg sans toucher au texte"""
    a=s.index('>')+1;out=[];i=a;end=s.rindex('</svg>')
    while i<end:
        m=re.compile(r'<(/?)(\w+)([^>]*?)(/?)>').match(s,i);assert m,(s[i:i+60])
        d=0;j=i
        while 1:
            m=re.compile(r'<(/?)(\w+)([^>]*?)(/?)>').search(s,j);j=m.end()
            if m[1]: d-=1
            elif not m[4]: d+=1
            if d==0: break
        out.append(s[i:j]);i=j
    return s[:a],out
def plein(e): return not re.search(r'#\w+0(\.\d+)?(>|$)',e[6]) or not re.search(r'#[0-9A-Fa-f]{6}[01]?\.?\d',e[6])
def fin(k,u='',b='',o='',ux=None,bx=None,nf=0,ox=None,rm=()):
    """u : après le sol ; b : après le fond ; o : tout devant ; nf : retire le voile sombre final"""
    head,ch=enf(SRC[k]);E_=FL[k];assert len(ch)==len(E_),(k,len(ch),len(E_))
    trans=lambda e:bool(re.search(r'(#[0-9A-Fa-f]{6}|#[0-9A-Fa-f]{3})(0(?:\.\d+)?|\.\d+)(>|$)',e[6])) and '>' in e[6]
    sol=[e[0] for e in E_ if e[2]<=2 and e[4]>=198 and e[5]>=290 and e[3]>90 and e[1] in('path','rect') and not trans(e)]
    fond=[e[0] for e in E_ if e[1]=='rect' and e[2]<=2 and e[4]>=198 and e[3]<=2 and e[5]>=150] or [1]
    ux=(sol[0] if sol else fond[-1]) if ux is None else fond[-1] if ux=='b' else sol[ux[0]] if isinstance(ux,tuple) else ux
    bx=fond[-1] if bx is None else bx
    ins={}
    if b: ins.setdefault(bx,[]).append(b)
    if u: ins.setdefault(ux,[]).append(u)
    rm=set(rm)
    if nf:
        v=[e[0] for e in E_ if trans(e) and e[1] in('path','rect') and e[3]>=150 and e[5]>=290 and e[2]<=2 and e[4]>=198]
        assert v,(k,'pas de voile');rm.add(v[-1])
    if ox is not None and o: ins.setdefault(ox,[]).append(o);o=''
    out=''.join(('' if i in rm else c)+''.join(ins.get(i,[])) for i,c in enumerate(ch))+o
    add=lambda s:s
    NEW[k]=(head,out)
    # identifiants : les ajouts viennent de lib (gA..), on les renomme pour éviter les collisions
def sauver(f):
    R_={}
    for k,(h,out) in NEW.items(): R_[k]=h+out+'</svg>'
    json.dump(R_,open(f,'w'),ensure_ascii=False);return R_
import lib
_o=lib.nid
def nid(p='gA'): _o.__globals__['_n'][0]+=1;return 'gZ'+str(_o.__globals__['_n'][0])
lib.nid=nid
