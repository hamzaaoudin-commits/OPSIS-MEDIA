# retouches : Superman (cape) et Burke et Wills (arbre à plat). python3 tools/covers_v8/deux.py -> deux.json
import os
ICI=os.path.dirname(os.path.abspath(__file__))
src=open(ICI+'/surg.py').read()
exec(compile(src.split("# Les Sept de Chicago")[0],ICI+'/surg.py','exec'))

# ---- cape de super-héros : col, deux attaches aux épaules, pans qui s'évasent et claquent au vent
def grande_cape(x,y,s,r=0):
    contour='M-30 -62 Q-14 -50 4 -52 Q20 -54 30 -68 Q44 -44 66 -30 Q88 -18 104 -26 Q94 2 98 30 Q102 56 118 72 Q92 70 78 92 Q66 70 40 82 Q28 100 2 96 Q-2 74 -26 76 Q-46 78 -62 96 Q-70 66 -58 36 Q-46 6 -44 -18 Q-42 -44 -30 -62Z'
    return at(x,y,s,
        P(contour,'#D71F26'),
        P('M-30 -62 Q-42 -44 -44 -18 Q-46 6 -58 36 Q-70 66 -62 96 Q-46 78 -26 76 Q-36 30 -18 -10 Q-12 -38 -30 -62Z','#A3101A'),
        P('M-6 -52 Q-6 0 -26 76 Q-2 74 2 96 Q10 30 6 -52Z','#B5141E'),
        P('M14 -55 Q34 6 40 82 Q66 70 78 92 Q66 30 24 -60Z','#B5141E'),
        P('M30 -68 Q44 -44 66 -30 Q88 -18 104 -26 Q94 2 98 30 Q102 56 118 72 Q92 70 78 92 Q76 20 30 -68Z','#EF3B33'),
        P('M6 -52 Q18 -4 40 82 Q28 100 2 96 Q10 30 6 -52Z','#E62D2C'),
        L('M30 -68 Q44 -44 66 -30 Q88 -18 104 -26','#FF8A6E',1.8),
        P('M-34 -66 Q-16 -52 4 -54 Q22 -56 34 -73 L40 -62 Q28 -42 4 -40 Q-20 -40 -38 -54Z','#8C0C16'),
        L('M-34 -66 Q-16 -52 4 -54 Q22 -56 34 -73','#FF6A55',2), r=r)
etiquette=lambda x,y,r: at(x,y,1,G(f'rotate({r})',R(-30,-12,62,30,'#000',2,.3),R(-34,-16,62,30,'#F6EEDA',2),C(-26,-8,2.4,'#5A2A2A'),texte2(1,6,'130 $',18,'#B8202A',.5)),L(f'M-26 -10 q-14 -14 -30 -12','#F4E9D0',1))

# A : la cape en plein ciel au-dessus de la ville
surg('lc02a','pt13',repl={146:S(skyline(214,'#2A1A55',21,None,26,66,16,30),skyline(216,'#140B30',5,'#FFC860',10,42,16,30),grande_cape(84,100,.92,-6),etiquette(142,190,-8))},rm=(146,))
# B : la cape qui sort de la planche à dessin
planche=at(100,214,1,G('rotate(-4)',R(-52,-10,108,52,'#000',2,.3),R(-56,-16,108,52,'#F6EEDA',2),L('M-48 -8 h40 v36 h-40Z M0 -8 h44 v16 h-44Z M0 14 h44 v14 h-44Z','#8A7E66',1.4)))
surg('lc02b','pt23',repl={72:S(poly([(56,212),(148,212),(178,60),(26,60)],'#FFF0C0',.16),grande_cape(96,128,.84,4),planche,etiquette(150,258,-10))},rm=(72,73,74,75,76,77,78,79))

# ---- arbre à plat, sans texture : quelques grandes masses de feuillage et un tronc en deux tons
def arbre(x,y,s,c1,c2,c3,tr,trl,mot=True):
    masses=[(-44,-128,30,22),(42,-124,32,22),(-16,-154,36,28),(24,-158,34,26),(2,-128,34,22)]
    return at(x,y,s,
        P('M-22 2 Q-8 -8 -9 -36 L-10 -100 Q-22 -112 -40 -122 L-36 -128 Q-18 -120 -6 -112 L-4 -140 H6 L7 -108 Q20 -118 36 -122 L40 -116 Q20 -108 11 -94 L10 -36 Q9 -8 24 2Z',tr),
        P('M2 -100 L7 -108 Q20 -118 36 -122 L40 -116 Q20 -108 11 -94 L10 -36 Q9 -8 24 2 H6 Q1 -20 2 -40Z',trl),
        *[E(a,b,w,h,c1) for a,b,w,h in masses],
        *[P(f'M{a-w} {b} Q{a-w} {b-h} {a} {b-h} Q{a+w} {b-h} {a+w} {b} Q{a+w*.4} {b-h*.45} {a-w*.2} {b-h*.35} Q{a-w*.8} {b-h*.25} {a-w} {b}Z',c2) for a,b,w,h in masses],
        E(-16,-164,20,11,c3),E(26,-166,18,10,c3),
        (R(-11,-86,26,20,'#F2CF92',9)+texte2(2,-71,'DIG',14,'#3A1808',.5)) if mot else '')
desert={'#8A5A86':'#B8582E','#5A3462':'#7A2E1C','#6A3E70':'#98422A','#462450':'#5A2014','#3A1A40':'#3A1408','#442248':'#4A1A0A','#361C3A':'#34120A','#4F2854':'#5A2410','#FFF3F0':'#B8582E','#D9B8C4':'#E8B87A','#FFE2EC':'#FFC8A0'}
camp=lambda:S(chameau(30,196,.42),man(56,196,22,'#160A0A'),man(68,197,20,'#160A0A'))
def outback(k,fin,nuit=False):
    h,ch=enfants(CV['pt08']); rm={9,51}|set(range(13,50))|set(range(52,len(ch)))
    surg(k,'pt08',repl={50:E(108,230,60,8,'#000',.4)+fin+bas(238)},rm=rm,text=desert)
rochers=S(*[P(f'M{x} {y} q{w*.2} {-w*.6} {w*.5} {-w*.55} q{w*.35} 0 {w*.5} {w*.55}Z','#6A2A14') for x,y,w in((14,238,22),(168,224,18),(150,250,26),(40,262,16))])
outback('ex17a',rochers+arbre(108,228,.98,'#4E5A22','#6A7A2A','#8E9A38','#3A1A0C','#7A3A18')+camp())
outback('ex17b',rochers+arbre(108,228,.98,'#14222C','#1E3440','#2C4A54','#120806','#4A2414')+camp()+glow(62,218,44,'#FF9A30',.8,ry=24)+P('M55 228 Q52 216 60 211 Q60 218 63 215 Q65 208 67 205 Q66 215 70 219 Q72 225 67 228Z','#FF8A20')+P('M59 228 Q58 221 63 218 Q63 224 67 222 Q68 226 66 228Z','#FFE070'))
W['ex17b']=re.sub(r'(<linearGradient id="gA0"[^>]*>).*?(</linearGradient>)',lambda m:m[1]+'<stop offset="0" stop-color="#0A1238"/><stop offset="1" stop-color="#05040A"/>'+m[2],W['ex17b'],count=1)

for k,s in list(W.items()):
    for n,i in enumerate(sorted(set(re.findall(r'\bid="([^"]+)"',s)),key=len,reverse=True)):
        s=re.sub(r'(id="|url\(#|href="#)'+re.escape(i)+r'(["\)])',lambda t:f'{t[1]}t{k}_{n}{t[2]}',s)
    W[k]=s
json.dump(W,open(ICI+'/deux.json','w'),ensure_ascii=False);print(list(W))
