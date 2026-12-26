#!/usr/bin/env python3
"""Ajoute les récits VOICES vh21 à vh27 (textes : data/vo_src/*.txt), à la première personne, à content.json et covers.json."""
import json,math,os,random
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
C=os.path.join(R,'data','content.json');CV=os.path.join(R,'data','covers.json')

def rc(x,y,w,h,f,o=1,ex=''):return '<rect x="%g" y="%g" width="%g" height="%g" fill="%s" opacity="%g"%s/>'%(x,y,w,h,f,o,ex)
def ci(x,y,r,f,o=1):return '<circle cx="%g" cy="%g" r="%g" fill="%s" opacity="%g"/>'%(x,y,r,f,o)
def el(x,y,rx,ry,f,o=1):return '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s" opacity="%g"/>'%(x,y,rx,ry,f,o)
def pa(d,f='none',s='none',w=0,o=1):return '<path d="%s" fill="%s" stroke="%s" stroke-width="%g" stroke-linecap="round" stroke-linejoin="round" opacity="%g"/>'%(d,f,s,w,o)
def man(x,y,h,f='#0b0a0d',flip=1):
    k=h/30.0
    return ('<g transform="translate(%g %g) scale(%g %g)" fill="%s"><circle cx="0" cy="-26.5" r="3.6"/>'
            '<path d="M-5.2 -21.5 Q0 -24 5.2 -21.5 L4.4 -10 L3.6 -10 L4.2 0 L1.2 0 L0 -8.5 L-1.2 0 L-4.2 0 L-3.6 -10 L-4.4 -10 Z"/></g>')%(x,y,k*flip,k,f)
def grad(i,stops):
    return '<linearGradient id="%s" x1="0" y1="0" x2="0" y2="1">%s</linearGradient>'%(i,''.join('<stop offset="%g" stop-color="%s"/>'%s for s in stops))
def cover(i,no,top,bot,body):
    g='vo%s'%i
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>'
      +grad(g+'a',[(0,top),(1,bot)])+grad(g+'s',[(0,'#9C040D'),(1,'#6F0109')])
      +'<linearGradient id="%sf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04050A" stop-opacity="0"/><stop offset="1" stop-color="#04050A" stop-opacity="0.85"/></linearGradient></defs>'%g
      +rc(0,0,200,300,'url(#%sa)'%g)+body+rc(0,200,200,100,'url(#%sf)'%g)
      +rc(0,0,28,300,'url(#%ss)'%g)+rc(28,0,1.5,300,'#EBE0CC')
      +'<text transform="translate(18 150) rotate(-90)" text-anchor="middle" style="font-family:var(--disp);font-weight:800;font-size:12px;letter-spacing:2.4px" fill="#EBE0CC">VOS HISTOIRES · N°%d</text></svg>'%no)

def waves(y,col,n=6,a=5,o=1):
    d='M28 %g'%y
    w=172/n
    for k in range(n):d+=' q %g %g %g 0'%(w/2,-a if k%2==0 else a,w)
    return pa(d+' L200 300 L28 300 Z',col,o=o)

def aldridge():
    r=random.Random(3)
    b=''.join(ci(34+r.random()*120,30+r.random()*70,.4+r.random()*.8,'#e8f0ff',.3+r.random()*.6) for _ in range(40))
    b+=ci(150,62,22,'#fbf2d0')+ci(150,62,40,'#fbf2d0',.14)
    b+=rc(28,112,172,188,'#0d2c45')
    for k in range(9): b+=rc(150-(6+k*3),118+k*9,12+k*6,2,'#fbf2d0',.55-k*.05)
    # le bateau qui s'éloigne
    b+=pa('M46 112 L88 112 L83 104 L52 104 Z','#04070d')+rc(56,94,16,10,'#04070d')+rc(60,97,6,4,'#ffc65c')+pa('M74 104 L74 82',s='#04070d',w=1.6)+ci(74,82,2.4,'#ffdf8a')+ci(74,82,7,'#ffdf8a',.25)
    b+=waves(150,'#0a2238',6,7)+waves(182,'#081a2c',4,10)
    # l'homme et ses deux bottes retournées
    def boot(x,y,a,f):
        # botte de pêche retournée : semelle en haut, pied sorti vers l'extérieur
        return ('<g transform="translate(%g %g) rotate(%g) scale(%g 1)">'%(x,y,a,f)
          +pa('M-9 30 L-8 -12 Q-8 -22 2 -22 L22 -21 Q30 -18 28 -9 Q24 -3 12 -5 Q10 6 11 30 Z','#3f8a52')
          +pa('M-8 -21 Q8 -26 23 -22',s='#e6c878',w=5)+pa('M-5 -8 L-6 24',s='#8fd09a',w=2,o=.7)+pa('M-9 24 L11 24',s='#245233',w=3)+'</g>')
    b+=boot(84,164,-20,-1)+boot(150,164,20,1)
    b+=ci(116,168,11,'#05080d')+pa('M94 188 Q100 176 116 180 Q132 176 138 188 Z','#05080d')+pa('M112 160 Q120 157 125 163',s='#fbf2d0',w=1.6,o=.9)
    b+=pa('M68 192 q 24 -6 48 0 t 50 0',s='#8fc4d8',w=1.6,o=.7)+pa('M82 204 q 18 -5 36 0 t 34 0',s='#8fc4d8',w=1.2,o=.45)
    return cover('a',21,'#07112a','#1b466a',b)

def lemons():
    r=random.Random(5)
    b=''.join(ci(34+r.random()*160,30+r.random()*200,.5+r.random()*1,'#9fd8e8',.15+r.random()*.3) for _ in range(46))
    # la coque du navire qui part à la dérive, tout en haut
    b+=pa('M96 0 L200 0 L200 26 Q156 34 118 26 Z','#03131b')+pa('M118 26 Q156 34 200 26',s='#5d98a6',w=1.6,o=.8)
    # cloche de plongée suspendue
    b+=pa('M58 92 L26 196 L118 196 L86 92 Z','#ffd36b',o=.09)
    b+=pa('M72 0 Q82 24 72 46 M80 0 Q128 20 132 30',s='#8a7a4a',w=1.6)
    b+=pa('M54 52 L54 96 M90 52 L90 96 M50 96 L94 96 M54 52 Q72 38 90 52',s='#b9c4c6',w=2.6)
    b+=ci(72,72,19,'#d99a24')+ci(72,72,19,'#04141c',.0)+pa('M54 66 Q72 58 90 66 M54 80 Q72 88 90 80',s='#8a5e12',w=2)+ci(72,72,7,'#04141c')+ci(72,72,4.2,'#ffe9a8')
    # câble rompu
    b+=pa('M80 90 C108 112 78 126 112 140',s='#ffcf4a',w=3.4)+pa('M112 140 l 7 2 m -7 -2 l 3 8 m -3 -8 l 8 -4',s='#ffcf4a',w=1.4)
    b+=pa('M170 196 C186 170 140 176 144 154',s='#ffcf4a',w=3.4)+pa('M144 154 l -6 -5 m 6 5 l 2 -8 m -2 8 l -9 0',s='#ffcf4a',w=1.4)
    # structure au fond
    b+=pa('M50 210 L182 210 M62 210 L52 252 M170 210 L182 252 M100 210 L100 252 M140 210 L140 252 M60 228 L172 228 M62 210 L100 250 M140 210 L172 250',s='#3f6f78',w=5)
    b+=pa('M50 204 L182 204',s='#6fa3a8',w=3)
    # plongeur à genoux sur la structure, casque et lampe
    b+=ci(128,178,28,'#fff3b8',.13)
    b+=pa('M116 204 L134 196 L148 204',s='#0c1115',w=7)+pa('M134 196 L128 182',s='#0c1115',w=11)+pa('M130 184 L116 194 L106 204',s='#0c1115',w=4.6)
    b+=rc(131,180,9,15,'#c8cfd1',1,' rx="3" transform="rotate(-18 135 187)"')+ci(123,174,8,'#d8a12e')+ci(119,175,3.2,'#fff7cf')
    b+=pa('M118 177 L86 204 L106 204 Z','#fff3b8',o=.18)
    b+=rc(28,252,172,48,'#02090d')
    return cover('b',22,'#0b4356','#01070c',b)

def bagenholm():
    b=ci(154,86,20,'#ffd9a0')+ci(154,86,40,'#ffd9a0',.18)
    b+=pa('M28 132 L70 70 L100 112 L134 58 L200 136 L200 170 L28 170 Z','#5a4a7a')
    b+=pa('M70 70 L84 90 L74 88 L66 96 L58 86 Z','#f3e6ee')+pa('M134 58 L156 86 L144 82 L134 94 L124 80 L116 84 Z','#f3e6ee')
    b+=pa('M28 128 Q96 150 200 118 L200 300 L28 300 Z','#e9eef8')+pa('M28 176 Q110 160 200 190 L200 300 L28 300 Z','#cfdcef')
    b+=pa('M62 140 C92 162 72 180 108 190',s='#ffffff',w=1.4)+pa('M68 138 C98 160 80 178 116 187',s='#8ea4c8',w=1.2)
    # torrent gelé
    b+=pa('M28 214 Q86 196 120 206 T200 196 L200 236 Q150 232 118 244 T28 248 Z','#7fb6d6')+pa('M40 224 q 20 -6 40 0 M132 220 q 24 -7 52 -2',s='#e8f8ff',w=1.6)
    b+=el(116,222,22,8,'#0b2234')+el(116,221,15,4,'#123a55')
    # les skis qui dépassent, tenus par deux silhouettes
    b+=pa('M108 221 L96 170',s='#d8262f',w=4.6)+pa('M122 221 L122 164',s='#d8262f',w=4.6)+pa('M96 170 q -3 -8 3 -10 M122 164 q 0 -9 6 -9',s='#d8262f',w=3.4)
    b+=man(66,222,42,'#14182c')+man(170,220,42,'#14182c',-1)+pa('M68 194 L100 186 M168 192 L122 182',s='#14182c',w=3.6)
    return cover('c',23,'#2b2a5e','#f09a72',b)

def oldham():
    b=ci(146,104,30,'#ffd47a')+ci(146,104,52,'#ffd47a',.2)
    b+=rc(28,134,172,166,'#14526e')
    b+=pa('M150 134 L170 116 L180 122 L188 112 L200 134 Z','#3b2a4a')
    for k in range(8): b+=rc(146-(8+k*4),139+k*8,16+k*8,2,'#ffd47a',.6-k*.06)
    b+=waves(168,'#0f4560',5,6)
    # voilier démâté, mât de fortune et petite voile
    b+=pa('M42 186 L150 186 L134 208 L62 208 Z','#e9e2d2')+pa('M50 196 L142 196',s='#b3272d',w=3.4)+rc(78,176,34,10,'#c9bfab')
    b+=pa('M96 186 L96 118',s='#2a1b12',w=4)+pa('M98 120 L132 170 L98 172 Z','#fff4df')
    b+=pa('M58 186 l -6 -16 M122 186 l 10 -5 l 4 6',s='#2a1b12',w=2.6)+pa('M42 190 C32 196 40 206 30 214',s='#d8d0bd',w=1.6)
    b+=man(130,186,30,'#111018')+pa('M128 162 L118 156',s='#111018',w=2.2)+ci(116,155,2.6,'#111018')
    b+=waves(214,'#0a3148',4,8)+pa('M50 232 q 22 -6 44 0 t 44 0',s='#7fc0d4',w=1.4,o=.6)
    return cover('d',24,'#3a2a5c','#f2955a',b)

def ghinsberg():
    r=random.Random(11)
    b=ci(112,64,46,'#d9f59a',.2)
    b+=pa('M28 96 Q80 60 112 100 Q148 58 200 92 L200 210 L28 210 Z','#1f5a34')
    b+=pa('M28 118 C52 106 66 130 74 120 L86 210 L28 210 Z','#0f3b24')+pa('M200 112 C176 100 160 128 148 118 L138 210 L200 210 Z','#0f3b24')
    b+=pa('M96 104 L128 104 L150 214 L74 214 Z','#dff3ee')+''.join(pa('M%g 108 L%g 212'%(99+k*5,80+k*11.5),s='#7fc4c0',w=1.6,o=.8) for k in range(7))
    b+=''.join(el(112+r.uniform(-42,42),214+r.uniform(-6,9),r.uniform(8,16),r.uniform(5,9),'#f4fffb',.75) for _ in range(14))
    b+=rc(28,220,172,80,'#0b2f2c')
    # radeau qui bascule au bord de la chute
    b+='<g transform="rotate(16 112 112)">'+''.join(rc(92,106+k*5,44,4.4,'#8a5a2e',1,' rx="2.2"') for k in range(3))+pa('M100 105 L100 121 M128 105 L128 121',s='#3a2414',w=2)+'</g>'
    b+=man(114,108,26,'#101008')+pa('M113 92 L102 82 M117 92 L130 86',s='#101008',w=2.2)
    def leaf(x,y,a,s,c):return '<g transform="translate(%g %g) rotate(%g) scale(%g)">'%(x,y,a,s)+pa('M0 0 C14 -16 42 -14 60 0 C40 12 14 14 0 0 Z',c)+pa('M4 0 L52 0',s='#0a2417',w=1)+'</g>'
    for x,y,a,s,c in [(26,178,-34,1,'#1c6b3a'),(24,214,-8,1.1,'#144f2c'),(204,184,214,1,'#1c6b3a'),(204,222,186,1.15,'#144f2c'),(30,60,28,.8,'#144f2c')]:b+=leaf(x,y,a,s,c)
    # les yeux du jaguar
    b+=el(52,150,4,2.6,'#ffd12e')+el(66,150,4,2.6,'#ffd12e')+el(52,150,1,2.4,'#111')+el(66,150,1,2.4,'#111')
    return cover('e',25,'#0d3a2c','#3f8a55',b)

def robertson():
    b=ci(64,72,18,'#fff1c4')+ci(64,72,36,'#fff1c4',.2)
    b+=rc(28,140,172,160,'#0f5272')
    # la goélette qui sombre
    b+='<g transform="rotate(34 146 128)">'+pa('M112 126 L184 126 L174 144 L124 144 Z','#6b3b23')+pa('M134 126 L134 62 M160 126 L160 74',s='#3a2416',w=3)+pa('M136 66 L136 112 L112 118 Z M162 78 L162 116 L182 120 Z','#f4ead2')+'</g>'
    b+=waves(146,'#0f5272',6,6)
    def fin(x,y,s):
        return '<g transform="translate(%g %g) scale(%g)">'%(x,y,s)+pa('M-14 0 C-8 -10 -4 -32 8 -40 C6 -24 8 -10 16 0 Z','#05090f')+pa('M-24 2 q 12 -5 24 0 t 26 0',s='#dff6ff',w=1.6,o=.8)+'</g>'
    b+=fin(66,160,1.15)+fin(176,176,.85)
    # canot et radeau, la famille
    b+=pa('M70 204 Q96 214 122 204 L116 216 L78 216 Z','#eadfc4')+pa('M96 204 L96 178',s='#3a2416',w=2)+pa('M98 179 L116 200 L98 200 Z','#d8452f')
    b+=pa('M122 208 L140 208',s='#eadfc4',w=1)+el(160,210,28,9,'#f07a1e')+el(160,207,19,4.6,'#7a3b10')
    b+=''.join(ci(x,y,3.4,'#0b0d14') for x,y in [(82,200),(106,201),(146,202),(156,200),(167,200),(176,203)])
    b+=waves(222,'#0a3850',4,7)
    b+=pa('M56 250 C80 230 120 236 132 250 C112 246 88 250 78 262 Z','#05090f',o=.9)+el(114,246,7,2.4,'#eef7fb',.9)
    return cover('f',26,'#2a6f97','#a9d7df',b)

def bailey():
    r=random.Random(13)
    b=ci(150,66,17,'#ffe0a0')+ci(150,66,34,'#ffe0a0',.2)
    b+=rc(28,116,172,184,'#0e5668')+rc(28,160,172,140,'#093a4e')
    b+=pa('M28 116 q 22 -5 43 0 t 43 0 t 43 0 t 43 0',s='#d8f4f4',w=2)
    # radeau orange et annexe
    b+=el(96,116,30,8,'#e96a12')+pa('M70 114 Q74 88 96 86 Q118 88 122 114 Z','#ff8a1f')+pa('M90 114 Q90 98 98 98 Q108 99 108 114 Z','#4a2008')
    b+=pa('M126 117 L138 117',s='#e9e2d2',w=1)+pa('M138 110 L174 110 L167 122 L144 122 Z','#eee6d4')+man(155,111,24,'#12141c')+pa('M153 96 L146 86',s='#12141c',w=2)+ci(145,84,3.4,'#d8262f')
    b+=''.join(ci(40+r.random()*150,132+r.random()*120,.6+r.random(),'#bfeaf0',.3) for _ in range(30))
    # la baleine dessous
    b+=pa('M38 204 C52 168 116 158 162 184 C174 190 180 190 186 178 C190 170 198 168 202 170 C196 178 196 184 200 190 C192 190 186 194 180 200 C150 228 82 240 52 226 C42 221 36 214 38 204 Z','#04141f')
    b+=pa('M44 216 C76 230 126 226 166 206',s='#1d4256',w=2)+pa('M50 222 C78 233 112 232 140 222',s='#1d4256',w=1.4)+ci(62,200,2.6,'#cfeef2')+pa('M96 214 C104 240 122 246 134 240 C120 236 114 228 112 214 Z','#04141f')
    return cover('g',27,'#f08a4b','#f9c98a',b)

H={
 'vh21':dict(f=aldridge,yr=2013,name="Le pêcheur et ses deux bottes",country='États-Unis',dates='Juillet 2013',who='John Aldridge',
   sub="Long Island, juillet 2013 — En pleine nuit, un pêcheur de homards tombe de son bateau, à soixante kilomètres des côtes. Personne ne l'a vu. L'équipage dort.",
   b="En pleine nuit, à soixante kilomètres des côtes, une poignée casse et un pêcheur bascule à la mer. Son bateau continue sans lui. Il n'a ni gilet ni balise, et ses deux compagnons dorment. Il lui reste une paire de bottes, et le temps avant qu'on remarque son absence.",
   h="Seul à l'eau, pendant que son bateau s'éloigne.",
   src=["Paul Tough, « A Speck in the Sea », The New York Times Magazine","Associated Press et CBS News, juillet 2013","John Aldridge et Anthony Sosinski, « A Speck in the Sea » (livre)"]),
 'vh22':dict(f=lemons,yr=2012,name="Cinq minutes d'air",country='Royaume-Uni (mer du Nord)',dates='Septembre 2012',who='Chris Lemons',
   sub="Mer du Nord, septembre 2012 — Un plongeur travaille à près de cent mètres de fond quand son navire se met à dériver. Le câble qui le relie à la vie casse.",
   b="Au fond de la mer du Nord, un plongeur répare un tuyau quand le navire au-dessus de lui perd sa position. Le cordon qui lui apporte l'air, la chaleur et la lumière se tend. Il lui reste une petite bouteille de secours, dans le noir complet.",
   h="Au fond de la mer, le câble casse.",
   src=["Récit de Chris Lemons à CBC (The Current), The National et Reader's Digest","Nautilus, « The Diver Who Witnessed His Own Death »","Documentaire « Last Breath »"]),
 'vh23':dict(f=bagenholm,yr=1999,name="Treize degrés sept",country='Norvège',dates='Mai 1999',who='Anna Bågenholm',
   sub="Narvik, mai 1999 — Une jeune chirurgienne tombe à ski dans un torrent gelé. La glace se referme au-dessus d'elle et ses amis ne peuvent pas la tirer de là.",
   b="Un soir de mai, au nord du cercle polaire, une jeune médecin skie avec deux collègues et traverse la glace d'un torrent. Ils la tiennent par les skis sans pouvoir la sortir. Commence une course contre le froid que personne, alors, ne croit gagnable.",
   h="Sous la glace, tenue par les skis.",
   src=["M. Gilbert et al., « Resuscitation from accidental hypothermia of 13·7 °C », The Lancet, 2000","Atlas Obscura, Cara Giaimo, 2016","Wikipedia, « Anna Bågenholm »"]),
 'vh24':dict(f=oldham,yr=1983,name="Quarante et un jours à la voile",country='Océan Pacifique',dates='Septembre–novembre 1983',who='Tami Oldham',
   sub="Pacifique, 1983 — Deux fiancés convoient un voilier de Tahiti vers la Californie. Un ouragan les rattrape en pleine mer.",
   b="Ils sont jeunes, ils s'aiment, et on les paie pour amener un voilier de Tahiti à San Diego. Au nord de l'équateur, la radio annonce un ouragan qui change de route. Quand elle rouvre les yeux, le bateau n'a plus de mâts.",
   h="Un ouragan, puis un bateau à ramener seule.",
   src=["UPI, 22 novembre 1983","Entretien de Tami Oldham Ashcraft, Stylist","Tami Oldham Ashcraft, « Red Sky in Mourning », 2002","Explorersweb"]),
 'vh25':dict(f=ghinsberg,yr=1981,name="Le guide qui ne savait pas nager",country='Bolivie',dates='1981',who='Yossi Ghinsberg',
   sub="Amazonie bolivienne, 1981 — Quatre hommes partent chercher un village perdu et de l'or. L'un d'eux va se retrouver seul dans la jungle.",
   b="À La Paz, un inconnu promet un village caché et des rivières pleines d'or. Un jeune voyageur le suit avec deux compagnons. La forêt use les vivres, puis la confiance, et la descente en radeau les sépare.",
   h="Seul dans la jungle, sans arme ni feu.",
   src=["The Jewish Chronicle, « I was lost in the Amazon jungle »","Entretien avec Larry King, CNN, 2006","Ami Magazine, 2018","Wikipedia, « Yossi Ghinsberg »"]),
 'vh26':dict(f=robertson,yr=1972,name="Six dans un canot",country='Océan Pacifique',dates='Juin–juillet 1972',who='Douglas Robertson',
   sub="Pacifique, 1972 — Une famille de fermiers anglais fait le tour du monde à la voile. À l'ouest des Galapagos, des orques percent la coque.",
   b="Ils ont vendu leur ferme pour voir le monde, parents et enfants sur une vieille goélette. Un matin, trois chocs soulèvent le bateau. Il leur reste deux minutes, un radeau, un petit canot et dix-huit boîtes d'eau.",
   h="Une famille, deux minutes pour quitter le bateau.",
   src=["Récit de Douglas Robertson, People","Dougal Robertson, « Survive the Savage Sea »","Wikipedia, « Dougal Robertson »"]),
 'vh27':dict(f=bailey,yr=1973,name="Le radeau et la baleine",country='Océan Pacifique',dates='Mars–juin 1973',who='Maurice Bailey',
   sub="Pacifique, 1973 — Un couple anglais a tout vendu pour vivre en mer. Une baleine blessée coule leur voilier, et commence la dérive.",
   b="Il est renfermé, elle ne sait pas nager, et ils ont vendu leur maison pour rejoindre la Nouvelle-Zélande à la voile. Au large des Galapagos, une baleine éventre la coque. Il leur reste un radeau, une annexe, et l'un à l'autre.",
   h="Un couple, un radeau, des mois de dérive.",
   src=["Maurice et Maralyn Bailey, « 117 Days Adrift », 1974","Sophie Elmhirst, « A Marriage at Sea », et son entretien à NPR","Wikipedia, « Maurice and Maralyn Bailey »"]),
}
def story(i):
    return [p.strip() for p in open(os.path.join(R,'data','vo_src',i+'.txt')).read().split('\n\n') if p.strip()]
def main():
    d=json.load(open(C));cv=json.load(open(CV));L=d['D']['VHD']
    for i,x in H.items():
        rec={'id':i,'name':x['name'],'sub':x['sub'],'dates':x['dates'],'country':x['country'],
             'job':'D’après le témoignage de '+x['who'],'src':'Sources : '+' ; '.join(x['src'])+'. Récit à la première personne écrit par OPSIS : ce ne sont pas les mots de '+x['who']+'.','body':story(i)}
        k=next((n for n,y in enumerate(L) if y['id']==i),None)
        if k is None: L.append(rec)
        else: rec={**L[k],**rec};L[k]=rec
        d['TH'][i]='voices';d['YR'][i]=x['yr'];d['BLURB'][i]={'b':x['b'],'h':x['h']};d['FMT'][i]=10
        d['FIN'][i]={'n':"Récit à la première personne, écrit par OPSIS d'après le témoignage public de "+x['who']+'.'}
        cv[i]=x['f']()
    # les trois premiers récits : même mention visible
    for y in L:
        if y['id'] in ('vh01','vh11','vh17') and not y['job'].startswith('D’après'):
            y['job']='D’après le témoignage '+('d’' if y['job'][0] in 'AEIOUY' else 'de ')+y['job']
    n=d['DLEN'].get('VHD',0)
    for y in L:
        if '_i' not in y:y['_i']=n;n+=1
    d['DLEN']['VHD']=max(n,max(y['_i'] for y in L)+1)
    json.dump(d,open(C,'w'),ensure_ascii=False,separators=(',',':'))
    json.dump(cv,open(CV,'w'),ensure_ascii=False,separators=(',',':'))
    print(len(L),'récits dans VHD')
if __name__=='__main__':main()
