import json,re
from collections import Counter
A=json.load(open('all.json'))
F=r"Ce qui (?:frappe|rend|reste|est|fait|compte|manque|suit)|Il faut (?:imaginer|toutefois|donc|aussi|distinguer|se|re|éviter)|détail|révélat|précisément|On (?:comprend|devine|peut|sait|pourrait|ne sait)|Mais |Reste |Il reste|C'est (?:là|ici|pourquoi|ainsi|que|un|une|le|la)|n'est pas .{3,60}[.:;,] (?:c'est|mais)|ne (?:se )?\w+ pas seulement|Cette (?:histoire|affaire|distinction|phrase)|l'histoire (?:ne|gagne|retient|montre)|Autrement dit|En réalité|Au fond|sources? (?:ne|disponibles|consultées)|prudence|Personne ne|Rien ne|Pourtant|jamais "
r=[]
for i,s in A.items():
    t=' '.join(x for x in s['b'] if x[0] not in '#@!');w=len(t.split());c=Counter(m.group(0).strip()[:24] for m in re.finditer(F,t));n=sum(c.values())
    r.append((round(n*1000/w,1),i,w,s.get('th') or 'portraits',s['t'],sum(c[k] for k in c if k.startswith('Mais'))))
r.sort(reverse=True)
for x in r:print(*x,sep=' | ')
