# pose dans data/covers.json les couvertures choisies (Let's do it B, Adidas et Puma A, Burke et Wills B, Sept de Chicago A)
import json,re
S=json.load(open('tools/covers_v8/surg.json'));D=json.load(open('tools/covers_v8/deux.json'))
choix={'pt00':S['pt00b'],'mq26':S['mq26a'],'ex17':D['ex17b'],'pr24':S['pr24a']}
C=json.load(open('data/covers.json'))
for c,(k,s) in enumerate(choix.items()):
    ids=sorted(set(re.findall(r'\bid="([^"]+)"',s)),key=len,reverse=True)
    for n,i in enumerate(ids):
        s=re.sub(r'(id="|url\(#|href="#)'+re.escape(i)+r'(["\)])',lambda t:f'{t[1]}zv{(c+1)*1000+n}{t[2]}',s)
    refs=set(re.findall(r'url\(#([^)]+)\)',s)); assert refs<=set(re.findall(r'\bid="([^"]+)"',s)),(k,refs)
    assert k in C; C[k]=s
json.dump(C,open('data/covers.json','w'),ensure_ascii=False,separators=(',',':'))
print('ok')
