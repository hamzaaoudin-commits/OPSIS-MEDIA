import json,sys
A=json.load(open('/tmp/tx/all.json'))
a,z=map(int,sys.argv[1:3])
for n in range(a,z+1):
    i='pt%02d'%n;b=A[i]['b'];k=next(j for j,p in enumerate(b) if 'Ce que dit son histoire' in p)
    w=lambda x:len(' '.join(p for p in x if p[0] not in '#@!').split())
    print(f"\n=== {i} {A[i]['t']} total {w(b)} avant {w(b[:k])} | "+' / '.join(p[1:] for p in b[:k] if p[0]=='#'))
    for j in range(max(0,k-7),len(b)):
        if b[j]!='*':print(f"[{j}] {b[j]}")
