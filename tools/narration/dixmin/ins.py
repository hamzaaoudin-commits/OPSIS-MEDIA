"""Allonge les histoires par insertion de scènes. ins/*.txt :
=== id
>>> début exact (unique) d'un paragraphe : ce qui suit s'insère APRÈS lui
~~~ début exact (unique) d'un paragraphe : ce qui suit le REMPLACE"""
import json,glob,re
d=json.load(open('/tmp/p7/base.json')); done=[]
nb=lambda ps:sum(len(p.split()) for p in ps if p[0] not in '#*@!')
for f in sorted(glob.glob('/tmp/p7/ins/*.txt')):
  for bl in re.split(r'^=== ',open(f).read(),flags=re.M)[1:]:
    i,rest=bl.split('\n',1); i=i.strip(); ps=d[i]; av=nb(ps)
    for m in re.split(r'^(?=(?:>>>|~~~) )',rest,flags=re.M):
      if not m.strip(): continue
      h,*t=[x.strip() for x in m.strip().split('\n') if x.strip()]
      k=h[4:].strip(); c=[j for j,p in enumerate(ps) if p.startswith(k)]
      if len(c)!=1: print('KO',i,len(c),k); continue
      j=c[0]
      ps[j+1 if h[0]=='>' else j:j+1]=t
    done.append(i); n=nb(ps); print(i,av,'→',n,'%.1f min'%(n/230),'' if n>=2300 else '  MANQUE %d'%(2300-n))
json.dump(d,open('/tmp/p7/out.json','w'),ensure_ascii=False)
print(len(set(done)),'faites ; reste',sum(nb(v)<2300 for v in d.values()))
