import re,sys
for f in sys.argv[1:]:
  L=open(f).read().split('\n');o=[]
  for i,l in enumerate(L):
    if l.startswith('>>> ') and i+1<len(L) and re.match(r'(>>> |~~~ |=== |$)',L[i+1]): continue
    o.append(l)
  open(f,'w').write('\n'.join(o))
