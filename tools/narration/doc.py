import json,re,sys
o=json.load(open('/tmp/tx/out.json'))
NUM=r"\b(?:\d[\d ]*|un|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|vingt|trente|quarante|cinquante|soixante|cent|cents|mille|millions?|milliards?)(?:[- ](?:et[- ])?(?:un|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|vingt|trente|quarante|cinquante|soixante|cents?|mille|millions?|milliards?))*\b"
rows=[];st={}
def paras(v): 
    return [p for p in v if p and not p.startswith('#') and p!='*' and '3114' not in p and '3919' not in p]
for i,v in o.items():
    v=v if isinstance(v,list) else v.get('body',v)
    P=paras(v); tot=0
    for k,p in enumerate(P):
        S=[s for s in re.split(r'(?<=[.!?])\s+',p) if s]
        if len(p)<150: continue
        L=[len(s.split()) for s in S]
        yrs=len(re.findall(r'\b(1[5-9]\d\d|20[0-2]\d)\b',p))
        nums=len(re.findall(NUM,p.lower()))-len(re.findall(r'\b(un|deux)\b',p.lower()))
        names=len(set(re.findall(r'(?<=[a-zé,] )([A-ZÉ][a-zéèï]+)',p)))
        short=sum(l<=7 for l in L)/len(L)
        w=len(p.split())
        starts=[s.split()[0].lower().strip(',') for s in S]
        chg=len(set(starts))/len(S)
        sc=(yrs*3+max(nums,0)*1.2+names*1.0)/w*100 + (short*8 if len(S)>5 else 0)
        rows.append((sc,i,k,len(P),w,p)); tot+=sc*w
    st[i]=tot/sum(len(p.split()) for p in P)
json.dump(rows,open('/tmp/doc.json','w'))
r=sorted(st.items(),key=lambda x:-x[1])
print(len(o),' '.join(f'{a}:{b:.1f}' for a,b in r[:70]))
print('median',r[len(r)//2][1], 'lc16',st.get('lc16'))
