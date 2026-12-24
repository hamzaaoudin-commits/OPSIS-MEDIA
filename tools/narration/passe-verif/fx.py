"""version courte : lignes  id|ancien|nouveau   ;  M|id|début para|<ou>ancre  (déplacer)  ;  X|id|début (supprimer)"""
import json,sys,re
P='/tmp/p3/new.json';o=json.load(open(P));raw=sys.stdin.read()
nb=lambda v:sum(len(p.split()) for p in v if p[0] not in '#*@!')
S=set();n=0
def f(k,s):
    c=[i for i,p in enumerate(o[k]) if p.startswith(s)]
    if len(c)!=1: print('KO',k,len(c),s[:60]);return None
    return c[0]
for l in raw.split('\n'):
    if not l.strip(): continue
    t=l.split('|')
    if t[0]=='M':
        k=t[1];i=f(k,t[2]);j=f(k,t[3][1:])
        if i is None or j is None: continue
        a=o[k][j];p=o[k].pop(i);j=o[k].index(a);o[k].insert(j if t[3][0]=='<' else j+1,p)
    elif t[0]=='X':
        k=t[1];i=f(k,t[2])
        if i is None: continue
        o[k].pop(i)
    else:
        if len(t)!=3: print('KO format',l[:80]);continue
        k,a,b=t;c=[i for i,p in enumerate(o[k]) if a in p]
        if len(c)!=1 or o[k][c[0]].count(a)!=1: print('KO',k,len(c),a[:70]);continue
        q=o[k][c[0]].replace(a,b);o[k][c[0]:c[0]+1]=[re.sub(r'  +',' ',x).strip() for x in q.split('¶') if x.strip()]
    S.add(k);n+=1
json.dump(o,open(P,'w'),ensure_ascii=False)
open('/tmp/p9/corrections_fx.txt','a').write(raw.strip()+'\n')
print(n,'ok ;',[(k,nb(o[k])-2300) for k in sorted(S) if nb(o[k])<2300])
