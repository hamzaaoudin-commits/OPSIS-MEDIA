#!/usr/bin/env python3
"""Remplace un passage : python3 tools/ext_rep.py id "ancien" "nouveau" (doit être unique)."""
import json,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
C=os.path.join(R,'data','content.json');d=json.load(open(C));idx={x['id']:x for v in d['D'].values() for x in v}
i,a,b=sys.argv[1:4];s=idx[i];n=0
for k,t in enumerate(s['body']):
    if a in t:s['body'][k]=t.replace(a,b);n+=1
if n!=1:print('!!',i,'occurrences:',n);sys.exit(1)
p=os.path.join(R,'data','opsis_v4',i+'.json')
if os.path.exists(p):
    x=json.load(open(p));x['body']=s['body'];json.dump(x,open(p,'w'),ensure_ascii=False,indent=1)
json.dump(d,open(C,'w'),ensure_ascii=False,separators=(',',':'))
