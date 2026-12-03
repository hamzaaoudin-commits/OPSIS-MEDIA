#!/usr/bin/env python3
"""Insère après le paragraphe commençant par un texte : python3 tools/ext_after.py fichier.json
Format : {"id":[["début du paragraphe ancre",["para",…]],…]} ; ancre "" = fin de l'histoire."""
import json,sys,os,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
C=os.path.join(R,'data','content.json');d=json.load(open(C));idx={x['id']:x for v in d['D'].values() for x in v}
ed=json.load(open(sys.argv[1]));bad=0
for i,ins in ed.items():
    b=idx[i]['body']
    for a,ps in ins:
        if a=='':b.extend(ps);continue
        k=[n for n,t in enumerate(b) if t.startswith(a)]
        if len(k)!=1:print('!!',i,'ancre',a[:30],len(k));bad+=1;continue
        b[k[0]+1:k[0]+1]=ps
    w=sum(len(t.split(' ')) for t in b);print(i,w,'OK' if w>=1060 else '!! <1060');bad+=w<1060
    p=os.path.join(R,'data','opsis_v4',i+'.json')
    if os.path.exists(p):
        x=json.load(open(p));x['body']=b;json.dump(x,open(p,'w'),ensure_ascii=False,indent=1)
json.dump(d,open(C,'w'),ensure_ascii=False,separators=(',',':'))
sys.exit(1 if bad else 0)
