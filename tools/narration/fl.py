import json,re,sys
o=json.load(open('/tmp/tx/out.json'));A=json.load(open('/tmp/tx/all.json'))
src=open('/dev/stdin').read() if 0 else ''
R=r"Ce qui (?:frappe|rend|reste|est|fait|compte|manque)|Il faut |Il ne faut|\bdétail\b|révélat|précisément|[Oo]n (?:comprend|devine)|C'est (?:là|ici|pourquoi|ce qui|précisément)|n'est (?:donc )?pas (?:seulement|simplement|une simple)|ne (?:se )?\w+ (?:donc )?pas seulement|Cette (?:histoire|affaire|distinction|précision|nuance|dimension)|[Ll]'histoire (?:ne|gagne|retient|montre|de)|[Ss]on histoire|Autrement dit|En réalité|sources? (?:ne|disponibles|consultées)|prudence|montre (?:que|aussi|comment)|rappelle|paradox|symbole|essentiel|important de|permet de comprendre|distinguer|ne doi(?:t|vent) pas|ne suffi|il serait|illustre|contexte|enjeu"
a,z=map(int,sys.argv[1:3]);n=0;w=0
for i in sorted(A):
    if i[:2]=='pt' or i in('ar01','pe01','sv18'):continue
    for k,p in enumerate(A[i]['b']):
        if p[0] in '#@*':continue
        c=len(re.findall(R,p.replace('’',"'")));L=len(p.split())
        if c>=2 or (c and L<25):
            n+=1
            if a<=n<=z:print(f"{i}[{k}/{len(A[i]['b'])-1}] {p}")
print(n)
