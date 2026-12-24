import json,re,xml.dom.minidom as X
F='/home/claude/opsis-media/data/covers.json'
raw=open('/tmp/cx/avant.json').read();c=json.loads(raw);n=json.load(open('/tmp/nv/new_min.json'));live=json.load(open('/tmp/p3/new.json'))
for k,s in n.items():
    assert k in live;X.parseString(s);ids=re.findall(r'\bid="([^"]+)"',s);assert len(ids)==len(set(ids))
    for u in re.findall(r'(?:url\(#|href="#)([^)"]+)',s): assert u in ids,(k,u)
    c[k]=s
json.dump(c,open(F,'w'),ensure_ascii=False,separators=(',',':') if '": "' not in raw[:200] else (', ',': '))
print(len(n),'couvertures',len(raw),'->',len(open(F).read()))
