#!/usr/bin/env python3
"""Intègre « Vos histoires » (data/opsis_v4/vh*.json) à D.VHD, TH, YR, BLURB, FMT, FIN et aux couvertures."""
import json,glob,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
C=os.path.join(R,'data','content.json');CV=os.path.join(R,'data','covers.json')
d=json.load(open(C));cv=json.load(open(CV))
for k in('TH','YR','FMT','FIN','BLURB'):d.setdefault(k,{})
d['D'].setdefault('VHD',[]);d['D'].setdefault('OGD',[])
def S(i,top,bot,lt,shapes):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300"><defs><linearGradient id="g%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs><rect width="200" height="300" fill="url(#g%s)"/><circle cx="100" cy="112" r="70" fill="%s" opacity=".9"/>%s</svg>'%(i,top,bot,i,lt,shapes))
def c(x,y,r,f,o=1):return '<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>'%(x,y,r,f,o)
def r(x,y,w,h,f,rx=0,t=''):return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>'%(x,y,w,h,rx,f,(' transform="%s"'%t if t else ''))
def p(dd,s,w,f='none'):return '<path d="%s" stroke="%s" stroke-width="%s" fill="%s" stroke-linecap="round"/>'%(dd,s,w,f)
def pg(pts,f):return '<polygon points="%s" fill="%s"/>'%(pts,f)

def card(i,svg,n):
    """Fiche « récap » : cadre fin, couverture en médaillon, bandeau vertical rouge pleine hauteur à gauche."""
    inner=svg[svg.index('>')+1:svg.rindex('</svg>')]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300">'
     '<rect width="200" height="300" fill="#0a0a0b"/>'
     '<g clip-path="url(#zc%s)"><g transform="translate(114 104) scale(.66) translate(-100 -150)">%s</g></g>'
     '<circle cx="114" cy="104" r="70" fill="none" stroke="#EDE6DA" stroke-width="2.5"/>'
     '<rect x="0" y="0" width="28" height="300" fill="url(#gt%s)"/>'
     '<text transform="translate(18 150) rotate(-90)" text-anchor="middle" style="font-family:var(--disp);font-weight:800;font-size:12px;letter-spacing:2.4px" fill="#EDE6DA">VOS HISTOIRES · N°%02d</text>'
     '<defs><clipPath id="zc%s"><circle cx="114" cy="104" r="70"/></clipPath><linearGradient id="gt%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B71C26"/><stop offset="1" stop-color="#8E141D"/></linearGradient></defs></svg>')%(i,inner,i,n,i,i)
RED='#F04A50';BONE='#EDE6DA'
COV={
# coque retournée, poche d'air, eau
'og01':('#0F3A46','#02080A','#D9E9EC',
  pg('34,150 166,150 148,208 52,208','#02080A')+r(34,146,132,6,'#02080A',2)+r(70,182,60,26,BONE,2)
  +p('M0 214 Q25 206 50 214 T100 214 T150 214 T200 214','#8CC7D2',2.5)+p('M0 232 Q25 224 50 232 T100 232 T150 232 T200 232','#8CC7D2',2)+p('M0 250 Q25 242 50 250 T100 250 T150 250 T200 250','#8CC7D2',1.6)
  +r(96,258,8,2,RED)+r(0,292,200,8,RED)),
# deux troncs, deux billets, route
'og02':('#4A1218','#0A0304','#EDE6DA',
  r(52,40,16,200,'#0A0304')+r(132,40,16,200,'#0A0304')
  +r(66,170,34,52,BONE,2,'rotate(-8 83 196)')+r(98,176,34,52,'#D9CFBF',2,'rotate(7 115 202)')
  +r(72,184,22,3,'#4A1218',1,'rotate(-8 83 196)')+r(104,190,22,3,'#4A1218',1,'rotate(7 115 202)')
  +r(0,246,200,54,'#050202')+r(0,268,200,3,RED)+r(0,292,200,8,RED)),
# horizon, soleil, auge sur un barrage
'og03':('#6B2B14','#0B0503','#E6B89A',
  r(0,140,200,160,'#0B0503')+p('M0 168 L200 168','#0B0503',1)
  +pg('52,176 148,176 136,198 64,198','#1A0B06')+r(62,196,76,6,'#C98A5E',2)
  +p('M30 236 Q70 222 100 230 T170 220','#C98A5E',2)+c(100,214,2.5,BONE)
  +r(0,292,200,8,RED)),
}
COV.update({
# aileron sur les vagues
'vh01':('#0F4C5C','#02090B','#BFE0E6',
  p('M0 200 Q25 190 50 200 T100 200 T150 200 T200 200','#8CC7D2',2.5)
  +pg('88,200 104,128 120,200','#02090B')+p('M0 222 Q25 212 50 222 T100 222 T150 222 T200 222','#8CC7D2',2)
  +r(70,206,64,5,BONE,2)+p('M0 244 Q25 236 50 244 T100 244 T150 244 T200 244','#8CC7D2',1.6)+r(0,292,200,8,RED)),
# dunes et feu de camp
'vh02':('#6B3A14','#0B0603','#F0C98F',
  p('M0 190 Q60 150 120 188 T200 176 L200 300 L0 300 Z','#120A04',1,'#120A04')
  +p('M0 230 Q70 200 140 232 T200 222 L200 300 L0 300 Z','#0B0603',1,'#0B0603')
  +pg('92,236 100,214 108,236','#F04A50')+pg('96,236 100,224 104,236','#F5C26B')
  +c(60,252,3,BONE)+c(76,256,3,BONE)+c(126,254,3,BONE)+r(0,292,200,8,RED)),
# table de restaurant, deux verres
'vh03':('#3A1A12','#070303','#E6B89A',
  r(0,214,200,86,'#070303')+r(0,212,200,4,'#C98A5E')
  +pg('70,160 94,160 88,212 76,212','#D9CFBF')+pg('108,160 132,160 126,212 114,212','#D9CFBF')
  +r(80,200,8,3,'#F04A50',1)+r(118,200,8,3,'#F04A50',1)
  +r(84,236,32,20,BONE,2,'rotate(-6 100 246)')+r(0,292,200,8,RED)),
# baie, poisson, lion de mer
'vh04':('#0F3A56','#02080C','#BFE0E6',
  p('M0 170 Q25 160 50 170 T100 170 T150 170 T200 170','#8CC7D2',2.5)
  +'<ellipse cx="100" cy="226" rx="40" ry="14" fill="#02080C"/>'+pg('138,226 160,212 160,240','#02080C')
  +c(78,222,2.5,BONE)+c(100,150,3,BONE,.8)+c(106,138,2,BONE,.6)
  +p('M0 262 Q25 254 50 262 T100 262 T150 262 T200 262','#8CC7D2',1.8)+r(0,292,200,8,RED)),
})
def star(x,y,r,f):
    import math
    pts=[]
    for k in range(10):
        a=-math.pi/2+k*math.pi/5;rr=r if k%2==0 else r*.42
        pts.append('%.1f,%.1f'%(x+rr*math.cos(a),y+rr*math.sin(a)))
    return pg(' '.join(pts),f)
W='#8CC7D2'
def waves(y,col=W,w=2):return p('M0 %d Q25 %d 50 %d T100 %d T150 %d T200 %d'%(y,y-8,y,y,y,y),col,w)
COV.update({
'vh05':('#1B1740','#05040C','#7C74C9',
  pg('104,70 82,128 100,128 88,188 126,112 106,112 120,70','#F5D86B')+r(40,196,120,10,'#05040C',3)+r(52,206,96,44,'#05040C',6)+r(40,222,16,34,'#05040C',4)+r(144,222,16,34,'#05040C',4)+r(0,292,200,8,RED)),
'vh06':('#1E5A3A','#030A06','#BFE3A8',
  p('M0 96 L200 190','#EDE6DA',2.5)+r(88,138,6,16,'#050B07',2,'rotate(26 91 146)')+pg('0,170 54,170 40,300 0,300','#050B07')+pg('200,230 150,230 160,300 200,300','#050B07')+pg('96,208 112,208 104,236','#EDE6DA')+r(0,292,200,8,RED)),
'vh07':('#2A1E3A','#06040A','#C9B6E8',
  ''.join(r(26+k*30,150,6,110,'#06040A') for k in range(7))+r(26,150,180,6,'#06040A')+r(60,236,86,28,'#EDE6DA',4)+r(110,222,40,16,'#EDE6DA',3)+c(78,268,9,'#06040A')+c(132,268,9,'#06040A')+r(0,292,200,8,RED)),
'vh08':('#3A1218','#080304','#F2A8AC',
  r(46,150,108,70,BONE,3)+p('M46 152 L100 196 L154 152','#3A1218',3)+c(100,196,13,RED)+c(100,196,6,BONE)+p('M30 250 L170 250','#EDE6DA',1.6)+r(0,292,200,8,RED)),
'vh09':('#2E2412','#080603','#E6D2A0',
  c(76,190,34,'#EDE6DA',.92)+c(124,190,34,'#F04A50',.9)+c(100,226,34,'#8CC7D2',.9)+r(0,292,200,8,RED)),
'vh10':('#4A3516','#0A0703','#F0D08F',
  r(56,138,88,104,'#0A0703')+''.join(r(66+k*22,138,6,104,'#8A6A2E') for k in range(4))+r(0,246,200,54,'#060402')+c(100,264,10,BONE)+r(0,292,200,8,RED)),
'vh11':('#0F3A46','#02080A','#BFE0E6',
  c(160,150,3,BONE)+r(60,206,80,8,'#02080A',2)+c(70,196,10,'#EDE6DA')+c(130,196,10,'#EDE6DA')+r(96,170,6,36,'#02080A')+waves(214)+waves(232,W,1.8)+waves(250,W,1.5)+p('M150 160 Q170 140 160 120','#6E7C80',3)+r(0,292,200,8,RED)),
'vh12':('#2A4560','#060A10','#DCE8F2',
  pg('0,230 70,110 130,200 160,150 200,230 200,300 0,300','#EDE6DA')+pg('0,260 60,180 120,250 200,200 200,300 0,300','#060A10')+r(104,238,4,30,BONE)+c(106,236,5,RED)+r(0,292,200,8,RED)),
'vh13':('#3A2A22','#0B0705','#E9D8C8',
  '<ellipse cx="100" cy="190" rx="38" ry="64" fill="#E9D8C8"/>'+c(100,124,16,'#E9D8C8')+p('M78 158 L96 176 L84 196 L102 212','#3A2A22',2.2)+r(130,236,38,8,'#B8AD9B',2,'rotate(-30 150 240)')+r(0,292,200,8,RED)),
'vh14':('#12303A','#02080A','#F0B07A',
  pg('0,230 40,170 80,220 120,160 160,210 200,180 200,300 0,300','#02080A')+pg('90,240 100,200 110,240','#F04A50')+pg('95,240 100,222 105,240','#F5C26B')+p('M100 196 Q80 160 108 130 Q130 100 112 70','#6E7C80',4)+r(0,292,200,8,RED)),
'vh15':('#0E4A4F','#020A0B','#BFE6E0',
  pg('30,110 90,110 90,300 30,300','#020A0B')+pg('150,110 210,110 210,300 150,300','#020A0B')+''.join(r(100+k*12,110,5,160,'#BFE6E0',2) for k in range(4))+waves(262,'#BFE6E0',2)+c(118,246,5,RED)+r(0,292,200,8,RED)),
'vh16':('#6B4A1E','#0B0703','#F0D8A0',
  p('M0 230 Q60 200 120 232 T200 220 L200 300 L0 300 Z','#0B0703',1,'#0B0703')+p('M20 262 Q100 240 180 266','#8CC7D2',3)+r(52,224,10,24,BONE)+r(72,224,10,24,BONE)+r(62,232,10,6,BONE)+r(100,224,10,24,BONE)+r(120,224,10,6,BONE)+r(120,224,10,24,BONE)+pg('140,224 150,224 150,232 160,224 160,248 150,240 150,248 140,248','#EDE6DA')+r(0,292,200,8,RED)),
'vh17':('#183A24','#030A05','#A8D8A0',
  pg('30,260 56,170 82,260','#030A05')+pg('70,260 104,150 138,260','#030A05')+pg('120,260 150,180 180,260','#030A05')+c(100,270,9,'#6E7C80')+p('M92 270 L108 270','#EDE6DA',2)+r(0,292,200,8,RED)),
'vh18':('#1E2A44','#04060C','#C8D6F0',
  pg('0,220 50,140 90,210 140,120 200,220 200,300 0,300','#04060C')+pg('46,200 140,170 150,200','#B9C6DB')+r(100,246,26,18,'#EDE6DA',2)+r(108,252,10,12,'#F5C26B')+r(0,292,200,8,RED)),
'vh19':('#2A3A22','#050A04','#C0D8A0',
  pg('0,130 70,130 80,300 0,300','#050A04')+pg('130,130 200,130 200,300 120,300','#050A04')+p('M92 200 Q100 250 96 300','#8CC7D2',3)+r(72,176,14,6,'#EDE6DA',2)+r(0,292,200,8,RED)),
'vh20':('#2A1A3A','#06030A','#C8A8F0',
  r(52,150,96,66,'#06030A',4)+r(58,156,84,54,'#2A1A3A',2)+star(74,184,8,'#F5D86B')+star(100,184,8,'#F5D86B')+star(126,184,8,'#F5D86B')+r(40,220,120,8,'#06030A',3)+r(0,292,200,8,RED)),
})
TH={'og01':'aventure','og02':'personnes','og03':'aventure','vh01':'aventure','vh02':'personnes','vh03':'personnes','vh04':'aventure',
'vh05':'aventure','vh06':'aventure','vh07':'personnes','vh08':'personnes','vh09':'personnes','vh10':'personnes','vh11':'aventure','vh12':'aventure',
'vh13':'personnes','vh14':'aventure','vh15':'aventure','vh16':'aventure','vh17':'aventure','vh18':'aventure','vh19':'aventure','vh20':'personnes'}
for f in sorted(glob.glob(os.path.join(R,'data','opsis_v4','[ov][hg]*.json'))):
    i=os.path.basename(f)[:-5];x=json.load(open(f));fam='VHD' if i.startswith('vh') else 'OGD'
    rec={'id':i,'name':x['name'],'sub':x['sub'],'dates':x['dates'],'country':x['country'],'job':x['job'],'src':' || '.join(x['src']),'body':x['body']}
    L=d['D'][fam];k=next((n for n,y in enumerate(L) if y['id']==i),None)
    if k is None:L.append(rec)
    else:L[k]=rec
    d['TH'][i]=TH[i];d['YR'][i]=x['yr'];d['BLURB'][i]=x['blurb'];d['FMT'][i]=x['fmt'];d['FIN'][i]={'n':x['note']}
    t,b,lt,sh=COV[i];cv[i]=card(i,S(i,t,b,lt,sh),int(i[2:])) if fam=='VHD' else S(i,t,b,lt,sh)

# couverture « Votre histoire » (même dessin que la tuile de l'accueil) pour la grande vue
import re
_sh=open(os.path.join(R,'src','shell.html'),encoding='utf-8').read()
_m=re.search(r'<svg class="vhsv" viewBox="0 0 200 300" aria-hidden="true">(.*?)</svg>',_sh,re.S)
_in=_m.group(1).replace('id="vcg"','id="gvcg"').replace('url(#vcg)','url(#gvcg)')
cv['vhcta']=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300">'+_in+
 '<text x="100" y="24" text-anchor="middle" style="font-family:var(--disp);font-weight:800;font-size:11px;letter-spacing:1.6px" fill="#EDE6DA">LES HISTOIRES</text>'
 '<text x="100" y="38" text-anchor="middle" style="font-family:var(--disp);font-weight:800;font-size:11px;letter-spacing:1.6px" fill="#EDE6DA">DE LA COMMUNAUTÉ</text></svg>')
json.dump(d,open(C,'w'),ensure_ascii=False,separators=(',',':'))
json.dump(cv,open(CV,'w'),ensure_ascii=False,separators=(',',':'))
print(len(d['D']['VHD']),'vos histoires,',len(d['D']['OGD']),'originals')
