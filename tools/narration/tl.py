import json,sys
A=json.load(open('/tmp/tx/all.json'));o=json.load(open('/tmp/tx/out.json'))
for k in sys.argv[2:]:
    b=A[k]['b'];f=set(o.get(k,b));print('==',k,A[k].get('t'),len(b))
    for i in range(max(0,len(b)-int(sys.argv[1])),len(b)):
        print(f'[{i}]'+('' if b[i] in f else 'x'),b[i])
