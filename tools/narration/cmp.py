import json,re,os,subprocess,unicodedata
O=json.load(open('orig.json'));N=json.load(open('out.json'))
H=json.loads(subprocess.run(['git','-C','/home/claude/opsis-media','show','HEAD:data/content.json'],capture_output=True,text=True).stdout)
def flat(x):
    if isinstance(x,str): return x
    if isinstance(x,dict): return ' '.join(flat(v) for v in x.values())
    if isinstance(x,list): return ' '.join(flat(v) for v in x)
    return str(x)
def na(s): return unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
units='un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize vingt trente quarante cinquante soixante cent cents mille million millions'.split()
def names(t):
    r=set()
    for s in re.split(r'(?<=[.!?…:«»])\s+|\n',t):
        w=re.findall(r"[A-Za-zÀ-ÿ\-]+",s)
        for x in w[1:]:
            if x[0].isupper() and len(x)>2: r.add(x)
    return r
V={'un':1,'une':1,'deux':2,'trois':3,'quatre':4,'cinq':5,'six':6,'sept':7,'huit':8,'neuf':9,'dix':10,'onze':11,'douze':12,'treize':13,'quatorze':14,'quinze':15,'seize':16,'vingt':20,'vingts':20,'trente':30,'quarante':40,'cinquante':50,'soixante':60}
def nums(t):
    out=set()
    for m in re.finditer(r"\d[\d  ]*",t): out.add(int(re.sub(r'\D','',m.group())))
    toks=re.findall(r"[a-zà-ÿ]+|[^\sa-zà-ÿ]",t.lower())
    cur=0;tot=0;on=False
    for w in toks+['.']:
        if w=='-' : continue
        if w=='et' and on: continue
        if w in V:
            v=V[w]
            if v==20 and cur%100==4: cur=cur-4+80
            else: cur+=v
            on=True
        elif w in('cent','cents'): cur=(cur or 1)*100; on=True
        elif w=='mille': tot+=(cur or 1)*1000;cur=0;on=True
        elif w in('million','millions'): tot+=(cur or 1)*10**6;cur=0;on=True
        elif w in ('milliard','milliards'): tot+=(cur or 1)*10**9;cur=0;on=True
        else:
            if on: out.add(tot+cur)
            cur=tot=0;on=False
    return out
R={}
for i in N:
    ref=flat(O.get(i,''))
    ref+=' '+flat(H['D'].get(i,'') if isinstance(H['D'],dict) else [x for x in H['D'] if x.get('id')==i])
    ref+=' '+flat(H['BOOK'].get(i,'') if isinstance(H['BOOK'],dict) else '')
    p='/tmp/g_'+i
    if os.path.exists(p): ref+=' '+open(p).read()
    t='\n'.join(N[i]) if isinstance(N[i],list) else flat(N[i])
    rn=na(ref)
    a=sorted(x for x in names(t) if na(x) not in rn)
    b=sorted(x for x in nums(t)-nums(ref) if x>4)
    R[i]=(a,b,len(ref.split()))
if __name__=='__main__':
    for i,(a,b,l) in sorted(R.items(),key=lambda k:-len(k[1][0])-len(k[1][1])): print(i,l,'|',','.join(a),'|',b)
