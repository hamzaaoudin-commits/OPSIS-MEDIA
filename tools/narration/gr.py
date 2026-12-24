import json,re
A=json.load(open('/tmp/tx/all.json'));o=json.load(open('/tmp/tx/out.json'))
F={k:o.get(k,A[k]['b']) for k in A}
pat=r"même page|[Ss]elon l['’]article|l['’]article ne|[Cc]e livre|[Cc]e chapitre|Son histoire n['’]a pas encore|histoire centrale|[Cc]et article|Wikip|[Ss]elon la page|[Ll]a page (de|en|cite|donne|indique|ne)|Ce qui frappe|Il faut imaginer|révélateur|[Cc]['’]est précisément|On comprend alors|Cette histoire (rappelle|montre|raconte|dit)|nous rappelle|nous enseigne|ne se résume pas|ne se limite pas|[Ll]e paradoxe|Il serait (faux|imprudent|inexact|tentant)|Il faut (distinguer|résister|éviter|se garder|rester prudent)|avec prudence|La source ne|[Ll]es récits (ne|diverg|vari)"
for k,b in F.items():
    for n,x in enumerate(b):
        for m in re.finditer(pat,x):
            if x[0] in '#@':continue
            a=x.rfind('. ',0,m.start())+1;z=x.find('. ',m.end());z=len(x) if z<0 else z+1
            print(k,n,x[a:z].strip()[:330]);break
