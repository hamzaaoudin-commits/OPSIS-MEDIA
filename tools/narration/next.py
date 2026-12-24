# écrit la prochaine série à lire : ids restants dans l'ordre
import json,re,glob
D={'sp10'}
for f in glob.glob('/tmp/tx/ed/z*.txt'):D|=set(re.findall(r'(?m)^=== (\w+)',open(f).read()))
D.add('lc16')
O=json.load(open('/tmp/tx/orig.json'));C=json.load(open('/tmp/tx/chk.json'))
L=[i for i in C if i not in D]+[i for i in O if i not in C and i not in D]
print(len(L),'restantes');print(*L)
