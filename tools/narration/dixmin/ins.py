"""Allonge les histoires par insertion de scènes. ins/*.txt :
=== id
>>> début exact (unique) d'un paragraphe : ce qui suit s'insère APRÈS lui
~~~ début exact (unique) d'un paragraphe : ce qui suit le REMPLACE (ce seul paragraphe)
~~~ début A ... début B : remplace du paragraphe A au paragraphe B inclus"""
import json,glob,re
d=json.load(open('/tmp/p7/base.json')); done=[]
nb=lambda ps:sum(len(p.split()) for p in ps if p[0] not in '#*@!')
for f in sorted(glob.glob('/tmp/p7/ins/*.txt')):
  for bl in re.split(r'^=== ',open(f).read(),flags=re.M)[1:]:
    i,rest=bl.split('\n',1); i=i.strip(); ps=d[i]; av=nb(ps)
    for m in re.split(r'^(?=(?:>>>|~~~) )',rest,flags=re.M):
      if not m.strip(): continue
      h,*t=[x.strip() for x in m.strip().split('\n') if x.strip()]
      if ' ... ' in h:
        k1,k2=[x.strip() for x in h[4:].split(' ... ')]
        c1=[j for j,p in enumerate(ps) if p.startswith(k1)]; c2=[j for j,p in enumerate(ps) if p.startswith(k2)]
        if len(c1)!=1 or len(c2)!=1 or c2[0]<c1[0]: print('KO',i,c1,c2,h); continue
        ps[c1[0]:c2[0]+1]=t; continue
      k=h[4:].strip(); c=[j for j,p in enumerate(ps) if p.startswith(k)]
      if len(c)!=1: print('KO',i,len(c),k); continue
      j=c[0]
      ps[j+1 if h[0]=='>' else j:j+1]=t
    done.append(i); n=nb(ps); print(i,av,'→',n,'%.1f min'%(n/230),'' if n>=2300 else '  MANQUE %d'%(2300-n))
json.dump(d,open('/tmp/p7/out.json','w'),ensure_ascii=False)
print(len(set(done)),'faites ; reste',sum(nb(v)<2300 for v in d.values()))
for k,v in d.items():
  s=[p[:24] for p in v if len(p)>24 and p[0] not in '#—']
  for x in {x for x in s if s.count(x)>1}: print('DOUBLON',k,x)
  h=[p for p in v if p[0]=='#']
  if len(h)!=len(set(h)): print('TITRE DOUBLE',k)
c=[(k,2300-nb(v)) for k,v in d.items() if k in done and nb(v)<2300]
print('courtes:',c,'| finies:',sum(nb(v)>=2300 for v in d.values()))
