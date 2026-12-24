# par.py fichier : "@id" puis "debut du paragraphe => nouveau paragraphe" (remplace tout le paragraphe)
import sys,glob,re
F={f:open(f).read().split('\n') for f in sorted(glob.glob('/tmp/tx/ed/*.txt'))}
sid=None;ok=0
for l in open(sys.argv[1]):
    l=l.rstrip('\n')
    if not l.strip(): continue
    if l.startswith('@'): sid=l[1:].strip(); continue
    a,b=l.split(' => ',1); n=0
    for f,L in F.items():
        cur=None
        for k,x in enumerate(L):
            m=re.match(r'=== (\S+)',x)
            if m: cur=m.group(1); continue
            if cur==sid and x.startswith(a): L[k]=b; n+=1
    if n==1: ok+=1
    else: print('??',sid,n,a[:50])
for f,L in F.items(): open(f,'w').write('\n'.join(L))
print(ok,'paragraphes')
