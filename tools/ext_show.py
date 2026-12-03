#!/usr/bin/env python3
"""Affiche des histoires numérotées : python3 tools/ext_show.py id… (mots comptés comme l'app)."""
import json,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
d=json.load(open(os.path.join(R,'data','content.json')))
idx={x['id']:x for v in d['D'].values() for x in v}
for i in sys.argv[1:]:
    s=idx[i];b=s['body'];w=sum(len(t.split(' ')) for t in b)
    print('=== %s | %s | %d mots | à ajouter ≈ %d\nSUB: %s'%(i,s['name'],w,max(0,1075-w),s['sub']))
    for k,t in enumerate(b):print('[%d] %s'%(k,t))
