#!/usr/bin/env python3
"""Insère des paragraphes : python3 tools/ext_apply.py fichier.json
Format : {"id":[[apres_index,["para",…]],…]}  (index = numéro affiché par ext_show, avant insertion ; -1 = au début)."""
import json,sys,os,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
C=os.path.join(R,'data','content.json');d=json.load(open(C))
idx={x['id']:x for v in d['D'].values() for x in v}
ed=json.load(open(sys.argv[1]));bad=0
for i,ins in ed.items():
    s=idx[i];b=list(s['body'])
    for a,ps in sorted(ins,key=lambda x:-x[0]):
        if a>=len(b):print('!!',i,'index hors limite',a);bad+=1;continue
        b[a+1:a+1]=ps
    w=sum(len(t.split(' ')) for t in b)
    txt='\n'.join(t for t in b if t[:1] not in '#@')
    pb=[]
    if w<1060:pb.append('%d mots (<1060)'%w)
    if '*' in txt:pb.append('astérisque')
    if re.search(r' [.,](?!\d)',txt):pb.append('espace avant ponctuation')
    if re.search(r'\bse? ?sont ils\b',txt):pb.append('?')
    print(i,w,'mots','OK' if not pb else '!! '+'; '.join(pb))
    bad+=bool(pb)
    s['body']=b
    p=os.path.join(R,'data','opsis_v4',i+'.json')
    if os.path.exists(p):
        x=json.load(open(p));x['body']=b;json.dump(x,open(p,'w'),ensure_ascii=False,indent=1)
json.dump(d,open(C,'w'),ensure_ascii=False,separators=(',',':'))
sys.exit(1 if bad else 0)
