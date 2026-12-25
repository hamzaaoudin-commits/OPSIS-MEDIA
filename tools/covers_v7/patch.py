import json,difflib,re
A=json.load(open('v/all.json'));ids=sum([open(f'q{i}').read().strip().split(',') for i in range(5)],[])
tok=lambda s:re.findall(r'<[^>]*>|[^<]+',s)
R=json.load(open('v/r.json'));bad=[]
for k in ids:
  if k in R: continue
  a,b,o=tok(A[k+'~2']),tok(A[k+'~3']),tok(A[k+'~1'])
  ops=[x for x in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if x[0]!='equal']
  mp={}
  for blk in difflib.SequenceMatcher(None,a,o,autojunk=False).get_matching_blocks():
    for i in range(blk.size): mp[blk.a+i]=blk.b+i
  ins=[]
  for t,i1,i2,j1,j2 in ops:
    if t=='replace': bad.append(k);break
    if t=='delete': continue
    if i1 in mp:p=mp[i1]
    else:
      q=i1-1
      while q>=0 and q not in mp:q-=1
      n=i1
      while n<len(a) and n not in mp:n+=1
      p=mp[q]+1 if (i1-q)<=(n-i1) or n>=len(a) else mp[n]
    # depth: must be 0 inside svg
    ins.append((p,b[j1:j2]))
  else:
    r=o[:]
    for p,x in sorted(ins,key=lambda z:z[0],reverse=True):
      # move forward to depth 1
      def dep(p):
        d=0
        for t in o[:p]:
          if t.startswith('</'):d-=1
          elif t.startswith('<') and not t.endswith('/>'):d+=1
        return d
      xs=''.join(x)
      bal=sum(1 for t in x if t.startswith('<') and not t.startswith('</') and not t.endswith('/>'))-sum(t.startswith('</') for t in x)
      if bal==0:
        while dep(p)!=1 and p<len(o)-1:p+=1
        r[p:p]=x
      else: bad.append(k+'!')
    R[k]=''.join(r)
for k in bad: 
  k=k.strip('!'); R[k]=A[k+'~1']
print(bad)
import xml.dom.minidom as m
for k in R:
  try:m.parseString(R[k])
  except Exception as e:print(k,e);R[k]=A[k+'~1']
json.dump(R,open('v/r.json','w'))
for k in R:A[k+'~r']=R[k]
json.dump(A,open('v/all.json','w'))
T=json.load(open('v/t2.json'))
for k in R:T[k+'~r']=T[k]
json.dump(T,open('v/t2.json','w'))
L=[]
for k in ids: L+= [k+'~r'] if A[k+'~1']==A[k+'~2'] else [k+'~r',k+'~3']
for n in range(0,len(L),44): open(f'v/m{n//44}','w').write(','.join(L[n:n+44]))
print(len(L))
