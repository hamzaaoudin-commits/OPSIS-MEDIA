"""stdin : blocs  "id\nANCIEN\n=>\nNOUVEAU"  séparés par une ligne ---  (∅ = supprimer)"""
import json,sys,re
P='/tmp/p3/new.json';o=json.load(open(P));raw=sys.stdin.read()
nb=lambda v:sum(len(p.split()) for p in v if p[0] not in '#*@!')
S=set();ok=0
for bl in re.split(r'^---\s*$',raw,flags=re.M):
    if not bl.strip(): continue
    k,r=bl.strip().split('\n',1);a,b=[x.strip('\n') for x in re.split(r'^=>[ ]*\n',r,flags=re.M)]
    k=k.strip();J='\n'.join(o[k])
    if ' [...] ' in a:
        x,y=a.split(' [...] ');
        if J.count(x)==1 and y in J[J.index(x):]:
            s=J.index(x);a=J[s:J.index(y,s)+len(y)]
    if J.count(a)!=1: print('KO',k,J.count(a),a[:70]);continue
    J=J.replace(a,'' if b.strip()=='∅' else b)
    o[k]=[re.sub(r'  +',' ',p).strip() for p in J.split('\n') if p.strip()];S.add(k);ok+=1
json.dump(o,open(P,'w'),ensure_ascii=False)
open('/tmp/p8/corrections.txt','a').write(raw.strip()+'\n---\n')
print(ok,'ok ;',[(k,nb(o[k])-2300) for k in S if nb(o[k])<2300])
