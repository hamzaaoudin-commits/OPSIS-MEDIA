# applique /tmp/tx/ed/*.txt  ->  data/long15.json
import json,re,glob,sys
sys.path.insert(0,'/tmp/tx')
from post import strip
A=json.load(open('/tmp/tx/all.json'));out={};O=json.load(open('/tmp/tx/orig.json'))
def rng(s,L=0):
    s=s.replace('end',str(L-1))
    r=[]
    for a in s.split(','):
        a=a.strip()
        if '-' in a:x,y=map(int,a.split('-'));r+=range(x,y+1)
        else:r.append(int(a))
    return r
CAT=json.load(open('/tmp/tx/cat.json'))
def auto(id):
    c=CAT.get(id)
    if not c or 'c' not in c or c.count('c')<8 or id in('fa01','sp10'):return set()
    b=A[id]['b'];d={k for k,x in enumerate(c) if x=='p'}
    n=len(b)
    for k in range(n-1,-1,-1):
        if c[k]=='H' and b[k][0] in '#*':
            j=k+1
            while j<n and j in d:j+=1
            if j>=n or (c[j]=='H' and b[j][0] in '#*'):d.add(k)
    return d
FIN={}
for blk in re.split(r'(?m)^=== ',open('/tmp/tx/fin.txt').read())[1:]:
    h,_,t=blk.partition('\n');i,n=h.split();FIN[i]=(int(n),[p.strip() for p in t.split('\n') if p.strip()])
DONE=set()
for f in sorted(glob.glob('/tmp/tx/ed/*.txt')):
    for blk in re.split(r'(?m)^=== ',open(f).read())[1:]:
        id,_,txt=blk.partition('\n');id=id.strip();b=A[id]['b'];rep={};ins={};dele=set(auto(id)) if '/r' in f else set();full=None;DONE.add(id)
        for m in re.finditer(r'(?ms)^\[([+-]?)([\d,\- end]+|all)\][ \t]*\n?(.*?)(?=^\[[+-]?(?:[\d,\- end]+|all)\]|\Z)',txt):
            k,n,t=m[1],m[2],[p.strip() for p in m[3].split('\n') if p.strip()]
            if n=='all':full=t
            elif k=='-':dele|=set(rng(n,len(b)))
            elif k=='+':ins[int(n)]=t
            else:
                r=rng(n,len(b));rep[r[0]]=t;dele|=set(r[1:])
        assert all(x<len(b) for x in list(rep)+list(ins)+list(dele)),id
        if full:nb=full
        else:
            nb=[]
            for n,p in enumerate(b):
                if id in FIN and n>=FIN[id][0]:break
                if n in rep:nb+=rep[n]
                elif n not in dele:nb.append(p)
                if n in ins:nb+=ins[n]
        if full:
            if nb[-1]=='>>FIN':nb=nb[:-1]+FIN[id][1]
        elif id in FIN:nb=nb+FIN[id][1]
        w=len(' '.join(x for x in nb if x[0] not in '#@!').split());w0=len(' '.join(x for x in b if x[0] not in '#@!').split())
        out[id]=nb;print(id,w0,'->',w,'!! court' if w<2070 else '')
for id,(n,t) in FIN.items():
    if id not in DONE:DONE.add(id);out[id]=A[id]['b'][:n]+t;print('fin',id)
for id,s in A.items():
    if id not in DONE and auto(id):out[id]=[p for k,p in enumerate(s['b']) if k not in auto(id)]
    b=[x if x[0] in '#*' else strip(x) for x in out.get(id,s['b'])]
    if id in out or b!=O[id]['b']:out[id]=b
import os
exec(open('/tmp/tx/subs.py').read())
for id,l in S.items():
    if id not in A:continue
    b=out.get(id,A[id]['b'])
    for x,y in l:b=[p.replace(x,y).strip() for p in b]
    out[id]=[p for p in b if p and p!='@']
# dédoublonne
for k in out:
    v=[];
    for p in out[k]:
        if len(p)>60 and p in v:v.remove(p)
        v.append(p)
    out[k]=v
for k in A:out.setdefault(k,A[k]['b'])
json.dump(out,open('/tmp/tx/out.json','w'),ensure_ascii=False)
