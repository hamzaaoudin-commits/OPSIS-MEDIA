import json,re
import xml.etree.ElementTree as ET
F='/home/claude/opsis-media/data/covers.json'
raw=open(F,encoding='utf8').read();d=json.loads(raw);n=json.load(open('/tmp/fz/toutm.json'));bad=[]
for k,s in n.items():
    assert k in d,k
    try: ET.fromstring(s)
    except Exception as e: bad.append((k,'xml',str(e)))
    ids=re.findall(r'\bid="([^"]+)"',s);refs=set(re.findall(r'url\(#([^)]+)\)|href="#([^"]+)"',s));refs={a or b for a,b in refs}
    if len(ids)!=len(set(ids)) or refs-set(ids) or [i for i in ids if not re.fullmatch(r'[gz]\w\d*',i)]: bad.append((k,'ids',refs-set(ids)))
    if 'viewBox="0 0 200 300"' not in s or 'xMidYMid slice' not in s: bad.append((k,'vb'))
    if len(re.findall(r'stop-color="(#[0-9A-Fa-f]{6})"',s)[:2])<2: bad.append((k,'teinte'))
    d[k]=s
print('ko',bad[:9],len(n),'max',max(map(len,n.values())))
sep=(',',':') if '": "' not in raw[:300] else (', ',': ')
if not bad: open(F,'w',encoding='utf8').write(json.dumps(d,ensure_ascii=False,separators=sep));print('écrit')
