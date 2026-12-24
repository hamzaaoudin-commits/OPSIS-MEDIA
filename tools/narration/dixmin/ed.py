# usage: ed.py fichier < paires  "A\n=>\nB\n---\n"
import sys
f=sys.argv[1];t=open(f).read()
for p in sys.stdin.read().split('\n---\n'):
  if '\n=>\n' not in p: continue
  a,b=p.split('\n=>\n');a=a.strip('\n');b=b.strip('\n')
  n=t.count(a)
  if n!=1: print('ED KO',n,a[:60]);continue
  t=t.replace(a,b if b!='∅' else '')
open(f,'w').write(t)
