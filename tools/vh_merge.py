#!/usr/bin/env python3
"""Intègre « Vos histoires » (data/opsis_v4/vh*.json) à D.VHD, TH, YR, BLURB, FMT, FIN et aux couvertures."""
import json,glob,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
C=os.path.join(R,'data','content.json');CV=os.path.join(R,'data','covers.json')
d=json.load(open(C));cv=json.load(open(CV))
for k in('TH','YR','FMT','FIN','BLURB'):d.setdefault(k,{})
d['D'].setdefault('VHD',[])
def S(i,top,bot,lt,shapes):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300"><defs><linearGradient id="g%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs><rect width="200" height="300" fill="url(#g%s)"/><circle cx="100" cy="112" r="70" fill="%s" opacity=".9"/>%s</svg>'%(i,top,bot,i,lt,shapes))
def c(x,y,r,f,o=1):return '<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>'%(x,y,r,f,o)
def r(x,y,w,h,f,rx=0,t=''):return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>'%(x,y,w,h,rx,f,(' transform="%s"'%t if t else ''))
def p(dd,s,w,f='none'):return '<path d="%s" stroke="%s" stroke-width="%s" fill="%s" stroke-linecap="round"/>'%(dd,s,w,f)
def pg(pts,f):return '<polygon points="%s" fill="%s"/>'%(pts,f)

def card(i,svg,n):
    """Fiche « récap » : cadre fin, couverture en médaillon, bandeau vertical rouge (ancien style des cartes du récap)."""
    inner=svg[svg.index('>')+1:svg.rindex('</svg>')]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300"><defs><clipPath id="cc%s"><circle cx="114" cy="100" r="66"/></clipPath>'
     '<linearGradient id="tg%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F04A50"/><stop offset=".55" stop-color="#D2232C"/><stop offset="1" stop-color="#EDE6DA"/></linearGradient></defs>'
     '<rect width="200" height="300" fill="#0a0a0b"/>'
     '<g clip-path="url(#cc%s)"><g transform="translate(114 100) scale(.62) translate(-100 -150)">%s</g></g>'
     '<circle cx="114" cy="100" r="66" fill="none" stroke="#EDE6DA" stroke-width="2.5"/>'
     '<rect x="0" y="0" width="28" height="300" fill="url(#tg%s)"/>'
     '<text transform="translate(18 150) rotate(-90)" text-anchor="middle" style="font-family:var(--disp);font-weight:800;font-size:12px;letter-spacing:2.4px" fill="#09090A">VOS HISTOIRES · N°%02d</text>'
     '<rect x="1" y="1" width="198" height="298" fill="none" stroke="#EDE6DA" stroke-opacity=".7" stroke-width="2"/></svg>')%(i,i,i,inner,i,n)
RED='#F04A50';BONE='#EDE6DA'
COV={
# coque retournée, poche d'air, eau
'vh01':('#0F3A46','#02080A','#D9E9EC',
  pg('34,150 166,150 148,208 52,208','#02080A')+r(34,146,132,6,'#02080A',2)+r(70,182,60,26,BONE,2)
  +p('M0 214 Q25 206 50 214 T100 214 T150 214 T200 214','#8CC7D2',2.5)+p('M0 232 Q25 224 50 232 T100 232 T150 232 T200 232','#8CC7D2',2)+p('M0 250 Q25 242 50 250 T100 250 T150 250 T200 250','#8CC7D2',1.6)
  +r(96,258,8,2,RED)+r(0,292,200,8,RED)),
# deux troncs, deux billets, route
'vh02':('#4A1218','#0A0304','#EDE6DA',
  r(52,40,16,200,'#0A0304')+r(132,40,16,200,'#0A0304')
  +r(66,170,34,52,BONE,2,'rotate(-8 83 196)')+r(98,176,34,52,'#D9CFBF',2,'rotate(7 115 202)')
  +r(72,184,22,3,'#4A1218',1,'rotate(-8 83 196)')+r(104,190,22,3,'#4A1218',1,'rotate(7 115 202)')
  +r(0,246,200,54,'#050202')+r(0,268,200,3,RED)+r(0,292,200,8,RED)),
# horizon, soleil, auge sur un barrage
'vh03':('#6B2B14','#0B0503','#E6B89A',
  r(0,140,200,160,'#0B0503')+p('M0 168 L200 168','#0B0503',1)
  +pg('52,176 148,176 136,198 64,198','#1A0B06')+r(62,196,76,6,'#C98A5E',2)
  +p('M30 236 Q70 222 100 230 T170 220','#C98A5E',2)+c(100,214,2.5,BONE)
  +r(0,292,200,8,RED)),
}
TH={'vh01':'aventure','vh02':'personnes','vh03':'aventure'}
for f in sorted(glob.glob(os.path.join(R,'data','opsis_v4','vh*.json'))):
    i=os.path.basename(f)[:-5];x=json.load(open(f))
    rec={'id':i,'name':x['name'],'sub':x['sub'],'dates':x['dates'],'country':x['country'],'job':x['job'],'src':' || '.join(x['src']),'body':x['body']}
    L=d['D']['VHD'];k=next((n for n,y in enumerate(L) if y['id']==i),None)
    if k is None:L.append(rec)
    else:L[k]=rec
    d['TH'][i]=TH[i];d['YR'][i]=x['yr'];d['BLURB'][i]=x['blurb'];d['FMT'][i]=x['fmt'];d['FIN'][i]={'n':x['note']}
    t,b,lt,sh=COV[i];cv[i]=card(i,S(i,t,b,lt,sh),sorted(glob.glob(os.path.join(R,'data','opsis_v4','vh*.json'))).index(f)+1)
json.dump(d,open(C,'w'),ensure_ascii=False,separators=(',',':'))
json.dump(cv,open(CV,'w'),ensure_ascii=False,separators=(',',':'))
print(len(d['D']['VHD']),'histoires « Vos histoires »')
