import json,sys
A=json.load(open('/tmp/tx/all.json'))
for i in sys.argv[1:]:
    s=A[i];w=len(' '.join(x for x in s['b'] if x[0] not in '#@!').split());print(f"\n=== {i} | {s['t']} | {w} mots | {s.get('th') or 'portraits'}")
    for n,p in enumerate(s['b']):print(f"[{n}] {p}")
