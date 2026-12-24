import json,re
A=json.load(open('/tmp/tx/all.json'));o=json.load(open('/tmp/tx/out.json'))
F={k:o.get(k,A[k]['b']) for k in A}
from collections import Counter
c=Counter();src=r"([Ss]elon|[Dd]['’]après) (?:le |la |l['’]|les |un |une )?(?:site |magazine |revue |journal |blog |Hollywood|New York|[A-Z])[^,.;:»]{2,40}"
for k,b in F.items():
    for i,x in enumerate(b):
        if x[0] not in '#@':c[k]+=len(re.findall(src,x))
print(c.most_common(45))
for k,b in F.items():
    for i,x in enumerate(b):
        if not x.strip():print('vide',k,i)
        if x[0]=='#' and (i==len(b)-1 or b[i+1][0]=='#'):print('titre orphelin',k,i,x)
        if x[0]=='@' and (i==len(b)-1 or b[i+1][0] in '#@'):print('@ orphelin',k,i,x)
        if re.match('[a-zéèàç]',x):print('minuscule',k,i,x[:60])
        if re.search(r'\s[,.]| \?\s*$^|\.\.(?!\.)|  ',x):print('typo',k,i,x[:80])
    d=[x for x,n in Counter(b).items() if n>1 and len(x)>40]
    if d:print('doublon',k,d[0][:60])
