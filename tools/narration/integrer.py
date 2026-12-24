# Textes définitifs -> data/content.json (une seule source, plus aucune extension cachée). Usage : python3 tools/narration/integrer.py out.json [base.json]
import json,sys,re
R='/home/claude/opsis-media/data/'
T=json.load(open(sys.argv[1]));base=json.load(open(sys.argv[2])) if len(sys.argv)>2 else None
wc=lambda b:len(' '.join(b).split())
if base:
    c=json.load(open('/home/claude/opsis-media/app/data/pack.json'))
    for k in('TXT','SYN','v'):c.pop(k,None)
    c['BOOK']['vies']=[k for k in sorted(base) if base[k].get('life')]
    c['LIVES']={}
    for ch in c['BOOK']['chapters']:ch.pop('closing',None);ch.pop('note',None)
else:c=json.load(open(R+'content.json'))
f=json.load(open(R+'feed.json'));n=0
def put(s):
    global n
    i=s['id']
    if i in T:s['body']=T[i];n+=1
    if base and i in base:
        if base[i].get('src'):s['src']=base[i]['src']
        s['name']=base[i]['title']
for a in c['D'].values():
    for s in a or []:
        if s and s.get('id') and 'body' in s:put(s)
for r in f['rows']:put(r['data']);r.pop('duration',None)
B=c['BOOK']
for p in B['portraits']:
    if p['id'] in T:p['body']=T[p['id']];p['words']=wc(p['body']);n+=1
for k,i in(('prologue','pt00'),('kanye','pt53')):
    if i in T:B[k]['body']=T[i];B[k]['words']=wc(T[i]);n+=1
json.dump(c,open(R+'content.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(f,open(R+'feed.json','w'),ensure_ascii=False,separators=(',',':'))
if base:
    for x in ['adventure_stories_15m','crime_mystery_15m','personnes_finance_15m','personnes_identites_15m','histoire_15m_extension','lives_15m','15m_three_stories','long15']:open(R+x+'.json','w').write('{"stories":{}}')
    open(R+'lives.json','w').write('{}')
print('textes posés',n)
