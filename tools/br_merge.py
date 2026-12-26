#!/usr/bin/env python3
"""Ajoute les histoires BRANDS mq26 à mq30 (textes : data/br_src/*.txt) à content.json et covers.json."""
import json,math,os,random
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
C=os.path.join(R,'data','content.json');CV=os.path.join(R,'data','covers.json')

def svg(i,top,bot,body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300"><defs><linearGradient id="g%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs><rect width="200" height="300" fill="url(#g%s)"/>%s</svg>')%(i,top,bot,i,body)
def rc(x,y,w,h,f,o=1,ex=''):return '<rect x="%g" y="%g" width="%g" height="%g" fill="%s" opacity="%g"%s/>'%(x,y,w,h,f,o,ex)
def ci(x,y,r,f,o=1):return '<circle cx="%g" cy="%g" r="%g" fill="%s" opacity="%g"/>'%(x,y,r,f,o)
def pa(d,f='none',s='none',w=0,o=1):return '<path d="%s" fill="%s" stroke="%s" stroke-width="%g" stroke-linecap="round" stroke-linejoin="round" opacity="%g"/>'%(d,f,s,w,o)
def man(x,y,h,f='#0b0a0d',flip=1):
    # petite silhouette lointaine debout, pieds en (x,y)
    k=h/30.0
    return ('<g transform="translate(%g %g) scale(%g %g)" fill="%s"><circle cx="0" cy="-26.5" r="3.6"/>'
            '<path d="M-5.2 -21.5 Q0 -24 5.2 -21.5 L4.4 -10 L3.6 -10 L4.2 0 L1.2 0 L0 -8.5 L-1.2 0 L-4.2 0 L-3.6 -10 L-4.4 -10 Z"/></g>')%(x,y,k*flip,k,f)

def dassler():
    b=ci(100,104,46,'#f6b45b',.95)+ci(100,104,66,'#f6b45b',.18)
    def fab(x0,dirn,col,win,n):
        s=''
        base=168
        for k in range(3):
            x=x0+k*22*dirn
            xa,xb=(x,x+22*dirn)
            s+=pa('M%g %g L%g %g L%g %g L%g %g Z'%(xa,base,xa,base-44,xb,base-30,xb,base),col)
        ch=x0+8*dirn
        s+=rc(min(ch,ch+10*dirn),76,10,52,col)+pa('M%g 70 q %g -10 %g -18 q %g -10 %g -20'%(ch+5*dirn,-9*dirn,2*dirn,9*dirn,-4*dirn),s='#2a1c24',w=9,o=.55)
        for k in range(3):
            for j in range(2):
                wx=x0+(k*22+5)*dirn; 
                s+=rc(min(wx,wx+11*dirn),142+j*12,11,7,win,.95)
        return s
    b+=fab(0,1,'#1b1119','#ffd98a',3)+fab(200,-1,'#1b1119','#8fd6e8',3)
    b+=pa('M0 166 L200 166 L200 300 L0 300 Z','#2a1a24')
    b+=pa('M92 166 L108 166 C122 190 90 205 126 228 C146 246 150 270 160 300 L40 300 C50 270 62 250 78 232 C112 208 78 188 92 166 Z','#e98f4e')
    b+=pa('M96 172 L104 172 M94 196 L110 196 M100 220 L118 222 M80 252 L120 252 M70 280 L134 280',s='#ffd59a',w=2.4,o=.85)
    b+=man(56,214,34)+man(148,214,34,flip=-1)
    return svg('mq26','#3a1c3c','#d96c43',b)

def lego():
    rnd=random.Random(7)
    b=ci(100,150,110,'#ff7a1a',.14)+ci(100,150,76,'#ff9a2a',.2)
    for k in range(34):
        x=18+rnd.random()*164; y=34+rnd.random()*90
        b+=ci(x,y,0.7+rnd.random()*1.5,'#ffc56b',.35+rnd.random()*.6)
    b+=pa('M46 176 C30 146 52 132 46 108 C62 120 66 132 64 142 C74 112 62 92 82 62 C86 92 104 96 100 122 C110 104 106 88 120 74 C118 104 144 118 134 142 C144 136 148 126 148 116 C166 136 168 156 152 178 Z','#e8481c')
    b+=pa('M62 178 C52 154 70 146 70 130 C82 140 80 150 84 154 C86 134 82 120 96 100 C98 126 116 132 112 150 C118 142 120 134 122 126 C136 144 142 160 132 178 Z','#ff9b24')
    b+=pa('M82 178 C74 166 86 158 88 144 C98 154 96 162 100 164 C102 154 104 148 110 142 C120 156 122 168 114 178 Z','#ffe08a')
    # atelier de bois : charpente noire devant les flammes
    b+=pa('M38 214 L38 160 L96 122 L154 160 L154 214 Z','none','#150c0a',7)
    b+=pa('M38 160 L154 160 M96 122 L96 214 M38 214 L96 160 L154 214 M66 141 L66 214 M126 141 L126 214',s='#150c0a',w=5)
    # maison épargnée
    b+=pa('M154 214 L154 172 L176 152 L198 172 L198 214 Z','#171b2c')+rc(170,182,12,13,'#ffe6a8')+pa('M176 182 L176 195 M170 188.5 L182 188.5',s='#171b2c',w=1.4)
    b+=rc(0,213,200,87,'#100b10')+pa('M20 222 L170 222',s='#c4521f',w=1.6,o=.6)+pa('M46 232 L150 232',s='#c4521f',w=1.2,o=.35)
    b+=man(22,215,32)
    return svg('mq27','#0b0f22','#3b1a1c',b)

def jet(x,y,ang,s=1.0,col='#f4f1e8'):
    return ('<g transform="translate(%g %g) rotate(%g) scale(%g)" fill="%s"><path d="M15 0 C13 -2.2 9 -2.4 5 -2.4 L-3 -13 L-6.5 -13 L-2 -2.4 L-9 -2.2 L-13 -6.5 L-15 -6.5 L-13 0 L-15 6.5 L-13 6.5 L-9 2.2 L-2 2.4 L-6.5 13 L-3 13 L5 2.4 C9 2.4 13 2.2 15 0 Z"/></g>')%(x,y,ang,s,col)

def fedex():
    rnd=random.Random(3)
    cx,cy=100,138
    b=''
    for k in range(60):
        b+=ci(rnd.random()*200,28+rnd.random()*230,0.5+rnd.random()*.7,'#cfd8ff',.2+rnd.random()*.4)
    b+=ci(cx,cy,42,'#ffb03a',.16)+ci(cx,cy,26,'#ffc65a',.3)
    pts=[(20,52),(96,36),(176,64),(186,142),(166,214),(100,230),(32,210),(14,132)]
    for x,y in pts:
        dx,dy=cx-x,cy-y; L=math.hypot(dx,dy)
        b+=pa('M%g %g L%g %g'%(x,y,cx,cy),s='#ffb03a',w=1.3,o=.8)
        t=.30
        jx,jy=x+dx*t,y+dy*t
        b+=ci(x,y,2.6,'#ffd37a')+jet(jx,jy,math.degrees(math.atan2(dy,dx)),.85)
    b+=ci(cx,cy,11,'#fff1c4')+ci(cx,cy,5,'#ff8a1f')
    b+=pa('M0 262 Q100 238 200 262 L200 300 L0 300 Z','#0a0c18')
    for k in range(11):
        b+=ci(10+k*18,263-22*math.sin(math.pi*(10+k*18)/200)*.5-1,1.6,'#ffcf73',.9)
    return svg('mq28','#070b22','#26305c',b)

def perrier():
    b=ci(100,160,98,'#2fbf86',.10)+ci(100,160,66,'#54e0a2',.10)
    # fiole de laboratoire
    b+=pa('M84 48 L116 48 M88 50 L88 100 L48 196 C40 214 50 224 66 224 L134 224 C150 224 160 214 152 196 L112 100 L112 50',s='#e9fff6',w=3.4)
    b+=pa('M68 148 C84 141 100 156 116 149 C122 146 128 146 132 148 L150 196 C157 212 148 220 134 220 L66 220 C52 220 43 212 50 196 Z','#1f9e6a',o=.92)
    b+=pa('M68 148 C84 141 100 156 116 149 C122 146 128 146 132 148',s='#a9f5d0',w=2.2)
    for x,y,r_ in [(78,206,4),(92,190,3),(110,208,5.5),(124,186,3.2),(72,178,2.6),(104,170,2.4),(134,204,3),(96,132,2.6),(105,114,3),(95,92,2.2),(104,74,3.4),(99,36,4),(112,28,2)]:
        b+='<circle cx="%g" cy="%g" r="%g" fill="none" stroke="#e9fff6" stroke-width="1.3" opacity=".85"/>'%(x,y,r_)
    # la bulle noire
    b+=ci(101,182,15,'#07110d')+ci(101,182,21,'#07110d',.28)+ci(95,176,3.4,'#e9fff6',.7)
    b+=pa('M58 196 L78 150',s='#ffffff',w=4,o=.22)
    b+=rc(0,224,200,76,'#04160f')+pa('M30 232 L170 232',s='#54e0a2',w=1.4,o=.5)
    return svg('mq29','#06231c','#0d4a37',b)

def ruth():
    b=ci(100,96,86,'#ffd9e0',.10)
    b+=pa('M6 58 Q100 86 194 56',s='#f6efe6',w=1.6,o=.9)
    def dress(x,y,s,col,kind):
        g='<g transform="translate(%g %g) scale(%g)">'%(x,y,s)
        g+=pa('M-9 -2 L-9 8 M9 -2 L9 8',s='#f6efe6',w=2.4)
        if kind==0: d='M-12 6 L-6 6 L0 13 L6 6 L12 6 L9 34 L28 84 Q0 94 -28 84 L-9 34 Z'
        elif kind==1: d='M-14 6 L-5 6 Q0 12 5 6 L14 6 L22 24 L14 28 L11 22 L9 36 L20 66 Q0 72 -20 66 L-9 36 L-11 22 L-14 28 L-22 24 Z'
        else: d='M-11 6 L-6 6 L0 16 L6 6 L11 6 L10 34 L13 74 Q0 77 -13 74 L-10 34 Z'
        g+=pa(d,col,'#fff7ee',2.4)
        # languettes de la poupée de papier
        for tx,ty,dx in [(-12,8,-1),(12,8,1),(-10,44,-1),(10,44,1)]:
            g+=rc(tx if dx>0 else tx-8,ty,8,6,'#fff7ee')
        return g+'</g>'
    b+=dress(38,68,.95,'#2f7f8f',1)+dress(100,74,1.35,'#e0325a',0)+dress(164,66,.95,'#d79a2b',2)
    b+=rc(0,226,200,74,'#150a14')
    b+=pa('M82 226 L118 226 L150 262 L50 262 Z','#e0325a',o=.22)
    b+=man(100,226,30,'#f6efe6') if False else man(52,228,40,'#0b0509')
    return svg('mq30','#2a1030','#6b2440',b)

def story(i):
    out=[]
    for blk in open(os.path.join(R,'data','br_src',i+'.txt')).read().split('\n\n'):
        blk=blk.strip()
        if blk:out.append(blk)
    return out

H={
'mq26':dict(f=dassler,name='Adidas et Puma : la guerre des frères Dassler',job='Adi et Rudolf Dassler',country='Allemagne',dates='1924 – 2009',yr=1948,
  sub="Herzogenaurach, Bavière — Deux frères fabriquent des chaussures de sport dans la buanderie de leur mère. Vingt-cinq ans plus tard, chacun a son usine, de part et d'autre de la même rivière.",
  b="Herzogenaurach, années 1920. Adi Dassler fabrique des chaussures de sport dans la buanderie de sa mère, et son frère Rudolf les vend. Ensemble, ils vont chausser les champions des Jeux de Berlin.",h="Deux frères, un atelier, et une petite ville qui devra choisir son camp.",
  src=["Wikipédia (Dassler brothers feud ; Adi Dassler)","History.com (rivalité Adidas-Puma)","Fortune, 22 mars 2013","Newsweek (histoire d'Adidas et Puma)","Vice (Brian Blickenstaff), citant Barbara Smit, Sneaker Wars"],
  note="Établi (sources citées) : frères nés en 1898 et 1900, atelier dans la buanderie, forge Zehlein, adhésion au parti nazi en 1933, Jesse Owens en 1936, scission de 1948, Ruda puis Puma, Adidas en 1949, ville divisée, morts en 1974 et 1978. Présenté comme récit rapporté : vélo, abri antiaérien, pacte sur Pelé et lacets payés."),
'mq27':dict(f=lego,name='LEGO : la nuit où l’atelier a brûlé',job='Ole Kirk Kristiansen',country='Danemark',dates='1924 – 1960',yr=1942,
  sub="Billund, mars 1942 — Au milieu de la nuit, la fabrique d'un menuisier danois part en flammes. Vingt-six personnes travaillent pour lui et le pays est occupé.",
  b="Billund, Danemark, mars 1942. À trois heures du matin, on réveille le menuisier Ole Kirk Kristiansen : sa fabrique de jouets en bois brûle. Ce n'est pas la première fois qu'il voit son atelier en feu.",h="La fabrique est en cendres, et vingt-six personnes en dépendent.",
  src=["LEGO, History : The beginning of the LEGO Group","LEGO, History : Godtfred Kirk Christiansen","History.com (Erin Blakemore)","Wikipédia (Ole Kirk Christiansen ; History of Lego)","History Hit","Mental Floss"],
  note="Établi (LEGO History, Wikipédia) : incendies de 1924 et 1942, emprunt familial, nom Lego, canards et troisième couche de vernis, banque de Vejle, briques Kiddicraft, brevet de janvier 1958, mort le 11 mars 1958, incendie de 1960. Présenté comme récit rapporté : yo-yo coupés en roues."),
'mq28':dict(f=fedex,name='FedEx : les cinq mille derniers dollars',job='Frederick W. Smith',country='États-Unis',dates='1965 – 2025',yr=1973,
  sub="Memphis, 1973 — Quatorze petits avions, une promesse de livraison en une nuit et une caisse qui se vide. Le fondateur a vingt-huit ans.",
  b="Memphis, avril 1973. Quatorze petits jets attendent sur le tarmac. Frederick Smith, ancien officier des Marines, promet à l'Amérique qu'un colis confié le soir sera livré le lendemain.",h="Une entreprise aérienne à court d'argent, et un vol pour Las Vegas.",
  src=["EBSCO Research Starters (Federal Express begins operations)","People / AOL (juin 2025)","Yahoo Finance, citant Roger Frock, Changing How the World Does Business","MigFlug (Fred Smith)","Université de l'Oregon (thèse sur Federal Express)","Entrepreneur (Fred Smith)"],
  note="Établi (sources citées) : essai du 12 mars 1973 (six colis), 17 avril 1973 (14 Falcon, 186 colis, 25 villes, 389 employés), pertes des deux premières années, bénéfice en juillet 1975, loi de 1977, mort en juin 2025. Las Vegas : récit de Roger Frock, présenté comme tel."),
'mq29':dict(f=perrier,name='Perrier : le benzène dans la bouteille verte',job='Source Perrier, Gustave Leven',country='France, États-Unis',dates='1898 – 1992',yr=1990,
  sub="1990 — Un laboratoire américain se sert de Perrier comme d'une eau de référence, parce qu'elle est réputée pure. Ses résultats se mettent à clocher.",
  b="Caroline du Nord, début 1990. Des techniciens vérifient leurs instruments avec une eau réputée parfaitement pure : du Perrier. Cette fois, ils y trouvent quelque chose.",h="L'eau qui servait à tout vérifier ne l'était pas elle-même.",
  src=["UPI, 14 février 1990","Deseret News, 15 février 1990","Washington Post, 7 mars et 4 juillet 1990","Université de Caroline du Nord (blog NCM)","Communication et organisation (Perrier : la mise en système médiatique d'une crise)","Wikipédia (Perrier ; St John Harmsworth)","Mashed (histoire de Perrier)"],
  note="Établi (sources citées) : laboratoire du comté de Mecklenburg, rappel du 10 février puis mondial du 14 février 1990 (160 millions de bouteilles), filtre non changé, mention « nouvelle production », retrait de « naturally sparkling », rachat par Nestlé en 1992. Présenté comme récit de marque ou rapporté : massues de Harmsworth, bouteilles bouchées au pied."),
'mq30':dict(f=ruth,name='Ruth Handler : la femme derrière Barbie',job='Ruth Handler, cofondatrice de Mattel',country='États-Unis',dates='1916 – 2002',yr=1959,
  sub="New York, 1959 — Au salon du jouet, une dirigeante présente une poupée adulte dont les acheteurs ne veulent pas. Onze ans plus tard, c'est à son propre corps qu'il manque quelque chose.",
  b="New York, mars 1959. Ruth Handler présente au salon du jouet une poupée qui n'est pas un bébé mais une femme. Ses propres collaborateurs l'avaient prévenue : aucune mère ne l'achètera.",h="Elle a imposé une poupée dont personne ne voulait, puis il lui a fallu inventer autre chose.",
  src=["Wikipédia (Ruth Handler)","Harvard, Schlesinger Library (Ruth Handler)","Biography.com","Jewish Virtual Library","Encyclopedia.com","AOL (The remarkable life of Barbie creator Ruth Handler)","M. G. Lord, Forever Barbie"],
  note="Établi (sources citées) : Mattel fondé en 1945, salon du 9 mars 1959, prix de trois dollars, poupée Lilli, mastectomie en 1970, départ en 1975, Ruthton et Nearly Me en 1976, inculpation de 1978 sans contestation des charges, mort en 2002."),
}

def main():
    d=json.load(open(C));cv=json.load(open(CV));MQ=d['D']['MQD']
    for i,x in H.items():
        rec={'id':i,'name':x['name'],'sub':x['sub'],'dates':x['dates'],'country':x['country'],'job':x['job'],'src':'Sources : '+' ; '.join(x['src'])+'.','body':story(i)}
        k=next((n for n,y in enumerate(MQ) if y['id']==i),None)
        if k is None: MQ.append(rec)
        else: rec={**MQ[k],**rec};MQ[k]=rec
        d['TH'][i]='brands';d['YR'][i]=x['yr'];d['BLURB'][i]={'b':x['b'],'h':x['h']};d['FMT'][i]=15;d['FIN'][i]={'n':x['note']}
        cv[i]=x['f']()
    # la série est reconstruite par position (_i) et longueur (DLEN) à l'ouverture de l'app
    n=d['DLEN'].get('MQD',0)
    for y in MQ:
        if '_i' not in y:y['_i']=n;n+=1
    d['DLEN']['MQD']=max(n,max(y['_i'] for y in MQ)+1)
    json.dump(d,open(C,'w'),ensure_ascii=False,separators=(',',':'))
    json.dump(cv,open(CV,'w'),ensure_ascii=False,separators=(',',':'))
    print(len(MQ),'récits dans MQD')
if __name__=='__main__':main()
