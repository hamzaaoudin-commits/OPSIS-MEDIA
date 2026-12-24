import json,sys
a=json.load(open('/tmp/p7/base.json'));b=json.load(open('/tmp/p7/out.json'))
for k in sys.argv[1:]:
  print('=====',k); S=set(a[k]); B=b[k]
  for i,p in enumerate(B):
    new=p not in S
    near=any(0<=i+x<len(B) and B[i+x] not in S for x in(-1,1))
    if new: print('+ '+p)
    elif near: print('  '+(p if len(p)<330 else p[:130]+' […] '+p[-190:]))
    elif i and B[i-1] in S and not any(0<=i+x<len(B) and B[i+x] not in S for x in(-2,)): pass
