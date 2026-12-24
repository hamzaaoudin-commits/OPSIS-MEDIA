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
B0=json.load(open('/tmp/p7/base.json'))
for l in open('/tmp/p7/ins/deplacements.dep').read().split('\n'):
  if not l: continue
  t=l.split('|')
  if t[0]=='R':
    ps=d[t[1]]; h=[j for j,p in enumerate(ps) if t[2] in p]
    if len(h)!=1: print('KO R',l[:80],len(h)); continue
    ps[h[0]]=ps[h[0]].replace(t[2],t[3]).strip(); continue
  if t[0]=='X':
    ps=d[t[1]]; a=[p for p in ps if p.startswith(t[2])]; 
    if len(a)!=1: print('KO X',l); continue
    ps.remove(a[0]); c=[j for j,p in enumerate(ps) if p.startswith(t[3])]
    if len(c)!=1: print('KO X2',l)
    ps.insert(c[0],a[0]); continue
  k,s,m=t; ps=d[k]; sb=set(B0[k])
  c=[j for j,p in enumerate(ps) if p.startswith(s) and p in sb and ps[j-1] not in sb]
  if len(c)!=1: print('KO D',l,len(c)); continue
  i=c[0]; j=i-1
  while ps[j] not in sb: j-=1
  run=ps[j+1:i]; prev=ps[j]
  if m=='A': ps[j:i+1]=[prev,ps[i]]+run
  elif m=='B': ps[j:i]=run+[prev]
  elif m[0]=='>':
    q=[p for p in ps if p.startswith(m[1:])]
    if len(q)!=1: print('KO >',l,len(q)); continue
    del ps[j+1:i]; z=ps.index(q[0]); ps[z+1:z+1]=run
  else:
    f=' '+m[2:]
    if prev.count(f)!=1: print('KO S',l,prev.count(f)); continue
    a,b2=prev.split(f); ps[j:i]=[a]+run+[m[2:]+b2]
    sb.add(a)
for k in d: d[k]=[p for p in d[k] if p]
json.dump(d,open('/tmp/p7/out.json','w'),ensure_ascii=False)
print(len(set(done)),'faites ; reste',sum(nb(v)<2300 for v in d.values()))
for k,v in d.items():
  s=[p[:24] for p in v if len(p)>24 and p[0] not in '#—']
  for x in {x for x in s if s.count(x)>1}: print('DOUBLON',k,x)
  h=[p for p in v if p[0]=='#']
  if len(h)!=len(set(h)): print('TITRE DOUBLE',k)
c=[(k,2300-nb(v)) for k,v in d.items() if k in done and nb(v)<2300]
print('courtes:',c,'| finies:',sum(nb(v)>=2300 for v in d.values()))
