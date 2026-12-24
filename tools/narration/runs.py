import json,re,sys
N=json.load(open('/tmp/tx/out.json'))
def runs(i,lim=8,mn=3):
    print('=====',i)
    for p in N[i]:
        if p.startswith('#'): continue
        s=re.split(r'(?<=[.!?…])\s+',p); cur=[]
        for x in s+['x '*30]:
            if len(x.split())<=lim: cur.append(x)
            else:
                if len(cur)>=mn: print('-',' '.join(cur))
                cur=[]
a=[x for x in sys.argv[1:]]
for i in a: runs(i)
