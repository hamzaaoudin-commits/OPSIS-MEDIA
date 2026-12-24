import re,glob,sys
allf=sorted(glob.glob('/tmp/tx/ed/*.txt')); ok=0
cur=None
for l in open(sys.argv[1]):
    l=l.rstrip('\n')
    if not l: continue
    if l[0]=='@': cur=l[1:]; continue
    old,new=l.split('|',1); a,b=old.split('…',1) if '…' in old else (old,'')
    f=[x for x in allf if re.search(r'^=== '+cur+r'$',open(x).read(),re.M)][-1]
    s=open(f).read(); p=s.index('=== '+cur+'\n'); q=s.find('\n=== ',p+5); q=len(s) if q<0 else q
    t=s[p:q]
    if t.count(a)!=1: print('??',cur,t.count(a),a); continue
    i=t.index(a); j=t.find(b,i+len(a)) if b else i+len(a)
    if j<0: print('fin?',cur,b); continue
    j+=len(b)
    if '\n' in t[i:j] or j-i>700: print('long',cur,a,j-i); continue
    t=t[:i]+new+t[j:]; ok+=1
    open(f,'w').write(s[:p]+t+s[q:])
print(ok)
