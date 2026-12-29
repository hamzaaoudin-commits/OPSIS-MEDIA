# couvertures bâties à partir des dessins déjà dans l'app : même décor, nouveau sujet.
# python3 tools/covers_v8/surg.py -> surg.json
import os
ICI=os.path.dirname(os.path.abspath(__file__))
exec(compile(open(ICI+'/five.py').read().split("# ------------------------------------------------------------ Let")[0],ICI+'/five.py','exec'))
exec(open(ICI+'/tpl.py').read())
W={}
def surg(k,tpl,repl={},rm=(),text={}):
    h,ch=enfants(CV[tpl]); out=''
    for i,c in enumerate(ch):
        if i not in rm:
            for a,b in text.items(): c=c.replace(a,b)
            out+=c
        out+=repl.get(i,'')
    W[k]=h+out+'</svg>'

# Les Sept de Chicago : A = le tribunal et les pancartes ; B = la chaise du huitième accusé, bâillonnée
surg('pr24a','pt03',text={'>FREE<':'>PEACE<','#D4267E':'#B8202A','#C83A80':'#C8583A','#8E1C56':'#8E3424','#4E0E32':'#4E1812','#FFF3F8':'#FFF4E6','#F6CFE0':'#F0D8BC','#E9B0CA':'#DDB890','#FFF0F6':'#FFF4E6'})
chaise8=at(104,226,1,L('M-26 0v-46M22 0v-46M-26 -46v-52M22 -46v-52M-26 -20H22','#0C0E14',5),R(-30,-50,56,8,'#0C0E14',2),R(-28,-104,54,9,'#0C0E14',3),L('M-14 -96V-50M-2 -96V-50M10 -96V-50','#0C0E14',3),
  P('M-30 -88 Q-2 -78 26 -88 L27 -74 Q-2 -64 -31 -74Z','#F6F1E4'),P('M14 -79 q16 10 10 42 l-10 -2 q4 -20 -10 -32Z','#DDD4C0'),
  L('M-30 -62 Q-2 -52 26 -62 M-30 -54 Q-2 -44 26 -54 M-24 -28 Q0 -20 20 -28','#8A6A34',5),L('M-30 -62 Q-2 -52 26 -62 M-30 -54 Q-2 -44 26 -54 M-24 -28 Q0 -20 20 -28','#E9C888',2.4))
surg('pr24b','pt23',repl={72:chaise8},rm=(72,73,79))

# Adidas et Puma : A = les deux frères dos à dos au stade ; B = dos à dos devant le grand soleil
def frere(x,y,h,maillot,side):
    return man(x,y,h,'#100C14',coat=True,rim=maillot,side=side)
deux=lambda y,h:S(E(100,y+1,52,7,'#000',.45),frere(78,y,h,'#FF5A4A',-1),frere(122,y,h,'#5AB0FF',1))
surg('mq26a','pt06',repl={190:deux(220,112)+ballonf(100,226,1.3)},rm=set(range(190,202)))
surg('mq26b','pt13',repl={146:deux(222,128)+ballonf(100,230,1.4)},rm=(146,))

# Let's do it : A = le coureur devant le grand soleil ; B = la route de montagne
surg('pt00a','pt13',repl={146:E(100,216,44,6,'#000',.45)+run(92,218,122,'#0A0610',rim='#FFE0B0')},rm=(146,))
surg('pt00b','pt08',repl={51:E(84,232,34,5,'#000',.4)+run(78,234,92,'#160A18',shirt='#F2C14E',rim='#FFF0D0')},rm=(51,))

# Superman : A = la cape oubliée sur la chaise ; B = la cape qui s'envole
cape_chaise=at(104,226,1,L('M-26 0v-46M22 0v-46M-26 -46v-58M22 -46v-58','#0C0E14',5),R(-30,-50,56,8,'#0C0E14',2),R(-28,-108,54,9,'#0C0E14',3),
  P('M-34 -108 Q-2 -118 30 -108 Q34 -80 46 -40 Q52 -18 68 -6 Q44 6 30 -6 Q18 8 0 -2 Q-18 10 -30 -4 Q-44 6 -56 -4 Q-40 -30 -38 -62Z','#D2232C'),
  P('M-34 -108 Q-20 -90 -20 -60 Q-20 -30 -30 -4 Q-44 6 -56 -4 Q-40 -30 -38 -62Z','#9C121C'),P('M6 -112 Q18 -100 24 -70 Q30 -30 30 -6 Q44 6 68 -6 Q52 -18 46 -40 Q34 -80 30 -108Z','#EE4438'),
  L('M-8 -104 Q-4 -60 0 -4 M14 -100 Q22 -56 16 -2','#8E0F18',1.6),L('M-30 -110 Q-2 -100 26 -110','#F2C14E',3),C(-30,-110,4.6,'#F2C14E'),C(26,-110,4.6,'#F2C14E'))
cheque=at(146,250,1,G('rotate(-10)',R(-28,-14,60,32,'#000',2,.35),R(-32,-18,60,32,'#F6EEDA',2),texte2(-2,4,'130 $',17,'#B8202A',.5),L('M-24 9 h44','#8A7E66',1)))
surg('lc02a','pt23',repl={72:cape_chaise,78:cheque},rm=(72,73,79))
surg('lc02b','pt13',repl={146:cape(44,86,.98)+skyline(214,'#1A0E3E',5,'#FFC860',14,54,16,30)},rm=(146,))

# Burke et Wills : A = l'arbre sur la piste ; B = la nuit (dessin actuel enrichi)
desert={'#8A5A86':'#B8582E','#5A3462':'#7A2E1C','#6A3E70':'#98422A','#462450':'#5A2014','#3A1A40':'#3A1408','#442248':'#4A1A0A','#361C3A':'#34120A','#4F2854':'#5A2410','#FFF3F0':'#B8582E','#D9B8C4':'#E8B87A','#FFE2EC':'#FFC8A0'}
for i in range(13,50): pass
def outback(k,plus='',nuit=False):
    h,ch=enfants(CV['pt08']); rm={9,51}|set(range(13,50))|set(range(52,len(ch)))
    fin=terre(196,'#6A2A12',7,34)+tronc(104,228,.9)+S(chameau(30,196,.42),man(56,196,22,'#160A0A'),man(68,197,20,'#160A0A'))+plus+bas(236)
    surg(k,'pt08',repl={50:E(104,230,58,8,'#000',.45)+fin},rm=rm,text=desert)
outback('ex17a')
outback('ex17b',plus=glow(62,214,40,'#FF9A30',.8,ry=22)+P('M55 222 Q52 210 60 205 Q60 212 63 209 Q65 202 67 199 Q66 209 70 213 Q72 219 67 222Z','#FF8A20')+P('M59 222 Q58 215 63 212 Q63 218 67 216 Q68 220 66 222Z','#FFE070'))
h=W['ex17b']; h=re.sub(r'(<linearGradient id="gA0"[^>]*>).*?(</linearGradient>)',lambda m:m[1]+'<stop offset="0" stop-color="#0A1238"/><stop offset="1" stop-color="#05040A"/>'+m[2],h,1)
W['ex17b']=h.replace('#B8582E"','#4A2A4A"',0)

for k,s in list(W.items()):
    for n,i in enumerate(sorted(set(re.findall(r'\bid="([^"]+)"',s)),key=len,reverse=True)):
        s=re.sub(r'(id="|url\(#|href="#)'+re.escape(i)+r'(["\)])',lambda t:f'{t[1]}s{k}_{n}{t[2]}',s)
    W[k]=s
json.dump(W,open(ICI+'/surg.json','w'),ensure_ascii=False);print(list(W))
