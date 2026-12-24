import json,sys,re
sys.argv,ids=sys.argv[:1],sys.argv[1:]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):exec(open('/tmp/tx/ap.py').read())
for i in ids:
    d=auto(i);print(f"\n=== {i} | {A[i]['t']} | {A[i]['th']}")
    for n,p in enumerate(A[i]['b']):
        if n not in d:print(f"[{n}] {strip(p) if p[0] not in '#*' else p}")
