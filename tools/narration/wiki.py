import json,re
A=json.load(open('orig.json'));n=0;left=[]
W=r"(?:Wikip[ée]dia(?: et (?:Essential Vermeer|The Beat|le Dictionary of National Biography))?|(?:sa|la) page(?: de Wikip[ée]dia| Wikip[ée]dia)?(?: d['e] ?[A-Z][\w']+(?: [A-Z]\w+)?)?(?: sur Wikip[ée]dia)?(?: de l['’]expédition| du procès| du jeu| de la série de films| du film)?|la page (?:qui lui est )?consacrée(?: [àau]{1,2} [\w ]+?)?|l['’]article(?: de)? Wikip[ée]dia(?: consacré au documentaire)?|les récits repris par Wikip[ée]dia)"
P=r"(?:selon|d['’]après|rapporte|précise|indique|note|dit|raconte|écrit)"
cap=lambda s:s[:1].upper()+s[1:]
for i,s in A.items():
    b=[]
    for k,p in enumerate(s['b']):
        o=p
        if 'ikip' in p or re.search(r"\b(?:[Ss]elon|[Dd]['’]après) (?:la|sa) page",p):
            q=re.split(r'(?<=[.!?…])(\s+(?:»\s+)?)',p)
            for z in range(0,len(q),2):
                t=q[z]
                if not re.search(r"ikip|(?:elon|['’]après) (?:la|sa) page",t):continue
                # comparaison de sources : à la main
                if len(re.findall(r"\b[Ss]elon\b|[Dd]['’]après|ikip[ée]dia (?:parle|donne|date|place|dit|et|le place)|; ",t))>1 and re.search(r"diverg|diff[èe]r|, (?:tandis|alors) que|; ",t):continue
                u=re.sub(rf"^((?:«\s*)?)(?:Selon|D['’]après) {W}\s*[,:]\s*",lambda m:m[1]+'\0',t)
                u=re.sub(r"\0(.)",lambda m:m[1].upper(),u)
                u=re.sub(rf",\s*{P} {W},\s*",lambda m:' ' ,u) if not re.match(r"^(?:[^,]{0,60}\b(?:19|18|20|17)\d\d,|(?:Avant|Au|Aux|À|En|Dans|Après|Depuis|Pour|Puis|Parmi|Entre|Ce que|Pendant|Quand)\b[^,]*,)",u) else re.sub(rf",\s*{P} {W},\s*",', ',u)
                u=re.sub(rf"\s*,?\s*{P} {W}(?=\s*[.;:!?)]|$)","",u)
                u=re.sub(rf"\s+(?:selon|d['’]après) {W},",",",u)
                u=re.sub(rf"\s+(?:selon|d['’]après) {W} (?=[a-zàéê«])"," ",u)
                u=re.sub(r"\s+([.,])",r"\1",u);u=u.replace('ce qui est alors, ','ce qui est alors ')
                if u!=t:n+=1;q[z]=u
            p=''.join(q)
            if re.search(r"ikip|(?:elon|['’]après) (?:la|sa) page|[Ll]a page |cette page",p):left.append((i,k,p))
        b.append(p)
    s['b']=b
json.dump(A,open('all.json','w'),ensure_ascii=False)
json.dump(left,open('left.json','w'),ensure_ascii=False)
print(n,'phrases allégées ; restent',len(left),'paragraphes,',sum(len(x[2].split()) for x in left),'mots')
