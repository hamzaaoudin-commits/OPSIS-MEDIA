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
TH={'og01':'aventure','og02':'personnes','og03':'aventure','vh01':'aventure','vh02':'personnes','vh03':'personnes','vh04':'aventure'}
for f in sorted(glob.glob(os.path.join(R,'data','opsis_v4','[ov][hg]*.json'))):
    i=os.path.basename(f)[:-5];x=json.load(open(f));fam='VHD' if i.startswith('vh') else 'OGD'
    rec={'id':i,'name':x['name'],'sub':x['sub'],'dates':x['dates'],'country':x['country'],'job':x['job'],'src':' || '.join(x['src']),'body':x['body']}
    L=d['D'][fam];k=next((n for n,y in enumerate(L) if y['id']==i),None)
    if k is None:L.append(rec)
    else:L[k]=rec
    d['TH'][i]=TH[i];d['YR'][i]=x['yr'];d['BLURB'][i]=x['blurb'];d['FMT'][i]=x['fmt'];d['FIN'][i]={'n':x['note']}
    t,b,lt,sh=COV[i];cv[i]=card(i,S(i,t,b,lt,sh),int(i[2:])) if fam=='VHD' else S(i,t,b,lt,sh)
json.dump(d,open(C,'w'),ensure_ascii=False,separators=(',',':'))
json.dump(cv,open(CV,'w'),ensure_ascii=False,separators=(',',':'))
print(len(d['D']['VHD']),'vos histoires,',len(d['D']['OGD']),'originals')
