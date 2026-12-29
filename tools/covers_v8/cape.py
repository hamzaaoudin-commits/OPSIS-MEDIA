# Superman : la cape seule, longue, qui file dans le vent (pas un vêtement qui tombe de la taille)
import os
ICI=os.path.dirname(os.path.abspath(__file__))
exec(compile(open(ICI+'/five.py').read().split("# ------------------------------------------------------------ Let")[0],ICI+'/five.py','exec'))

def longue(x,y,s,r=0):
    """attache étroite au cou (0,0), tissu qui s'allonge et s'évase vers la droite"""
    haut='M-2 -16 C26 -34 52 -36 78 -22 C104 -8 128 -18 160 -52'
    contour=haut+' C158 -18 166 8 188 26 C164 26 156 40 160 66 C136 52 118 56 112 84 C92 62 68 58 56 76 C42 46 22 26 -2 14Z'
    return at(x,y,s,
        P(contour,'#D71F26'),
        P('M-2 14 C22 26 42 46 56 76 C68 58 92 62 112 84 C96 40 54 12 -2 4Z','#94101A'),
        P('M-2 -2 C46 -6 84 40 160 66 C136 52 118 56 112 84 C96 40 54 12 -2 4Z','#C4161F'),
        P('M-2 -10 C40 -26 74 2 108 6 C136 8 160 16 188 26 C164 26 156 40 160 66 C96 44 62 -12 -2 -6Z','#EC3A32'),
        P('M-2 -16 C26 -34 52 -36 78 -22 C104 -8 128 -18 160 -52 C158 -18 166 8 188 26 C150 4 110 6 78 -6 C50 -18 26 -18 -2 -10Z','#F6503F'),
        L(haut,'#FF9A7C',1.8),
        L('M4 -6 C44 -10 80 30 150 58 M6 -12 C50 -26 86 2 176 24','#7A0A14',1.4,.75),
        # col : deux revers et le lien du cou
        P('M-16 -24 Q2 -26 8 -12 Q0 -6 -6 -6Z','#B0121B'), P('M-18 18 Q0 22 8 10 Q0 4 -6 4Z','#8A0C15'),
        P('M-2 -16 Q-22 0 -2 14 Q-10 0 -2 -16Z','#B0121B'),
        L('M-6 -6 Q-20 -1 -6 4','#E9D9C0',1.6), r=r)
etq=lambda x,y,r: at(x,y,1,G(f'rotate({r})',R(-30,-12,62,30,'#000',2,.3),R(-34,-16,62,30,'#F6EEDA',2),C(-26,-8,2.4,'#5A2A2A'),texte2(1,6,'130 $',18,'#B8202A',.5)))
ciel=S(fill('M0 0H200V230H0Z',(0,'#2A2F6E'),(.55,'#C0607A'),(1,'#FFC07A')),stars(24,70,4))
W={}
# A : la cape file au-dessus de la ville, la foule lève les yeux
W['a']=cover('#2A2F6E','#0A0610',ciel,C(112,104,62,'#FFE3B0',.9),glow(112,104,120,'#FFD090',.6),
    skyline(212,'#3A1E55',21,None,24,62,16,30),skyline(216,'#1A0C32',5,'#FFC860',10,40,16,30),
    longue(34,100,.86,-4), etq(140,184,-7), fill('M0 214H200V302H0Z',(0,'#1A0C32'),(1,'#06030C')), tetes(252,'#2A1A45','#FF9A7A',n=6,s=.95))
# B : accrochée à l'antenne d'un toit, la nuit, devant la lune
W['b']=cover('#0C1440','#04030A',fill('M0 0H200V230H0Z',(0,'#0A1036'),(1,'#35407E')),stars(60,150,9),moon(118,92,52),
    skyline(214,'#141A46',33,'#FFD070',20,58,14,28),
    R(27,58,5,170,'#06040E'),R(16,70,27,3,'#06040E'),R(20,84,19,3,'#06040E'),C(29.5,57,3,'#FF5A46'),
    longue(36,108,.86,3),
    toits(232,'#120C28'), etq(76,194,-8), L('M46 120 Q60 160 56 180','#F4E9D0',.8), bas(240))
for k,s in list(W.items()):
    for n,i in enumerate(sorted(set(re.findall(r'\bid="([^"]+)"',s)),key=len,reverse=True)):
        s=re.sub(r'(id="|url\(#|href="#)'+re.escape(i)+r'(["\)])',lambda t:f'{t[1]}c{k}_{n}{t[2]}',s)
    W[k]=s
json.dump(W,open(ICI+'/cape.json','w'),ensure_ascii=False);print(list(W))
