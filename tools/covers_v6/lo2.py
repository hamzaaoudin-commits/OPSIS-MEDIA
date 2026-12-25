import re
from loin import *
src=open('/tmp/nv/ob3.py').read()
# ex19 : on retire le sac au premier plan, on met l'homme de dos au loin
def refait(mod,k,f_):
    s=open(f'/tmp/nv/{mod}.py').read();i=s.index(f"cov('{k}'");j=s.find("\ncov('",i+5);t=s[i:j if j>0 else None].rstrip();t2=f_(t);assert t2!=t,k
    g=dict(globals());m=__import__(mod);g.update({a:b for a,b in vars(m).items() if not a.startswith('__')});exec(t2,g)
def sans(t,a,b,r=''):
    i=t.index(a);j=t.index(b,i);return t[:i]+r+t[j:]
refait('ob3','ex19',lambda t:sans(sans(t,"at(100,238,1.350,omb(26,4)","L('M136 246","").replace("L('M136 246 L150 160','#5A3E22',3.600),",""),"0000","0000") if 0 else sans(t,"at(100,238,1.350,omb(26,4)","branche(0,40",""))
aj('ex19',sh(100,206,8),fig(100,206,42,'shirt','#C9B48A','stand',view='b',pants='#7A6A46',hat='f',hc='#A98E5E',hb='#4A3420',hair='#8A8076',rim='#FFF3B8',prop=R(-7.500,-76,15,20,'#6A5430',3)+L('M16 -84 V-2','#5A3E22',2.200)))
refait('ob6','pt53',lambda t:sans(t,"microp(100,154,94","poudre(60",""))
aj('pt53',fig(100,154,41,'sweat','#4A5A3A',pose('stand',er=(16,-76),wr=(5,-83),hkr='fist',el=(-14,-67),wl=(-20,-56),hkl='open'),view='f',pants='#2E2A30',hs='crop',hair='#14100E',sk=4,rim='#FFE9C0'),P('M0 262 '+' '.join(f'q4 -{6+(i*3)%4} 8 0' for i in range(26))+' V302 H0Z','#1A0A06'))
refait('ob7','sv16',lambda t:sans(t,"*[at(x,y-4,.95,P('M-9 0","terre(256",""))
aj('sv16',*[f(x,54,20,'parka',c,p,v='f',hat='helm',hc='#F2C94C',rim='#FFE9A8') for x,c,p in((40,'#E8783A','up'),(52,'#3E5A8A','stand'),(150,'#E8783A','stand'),(162,'#C8302E','up'))],*[sh(x,246,5)+fig(x,246,31,'shirt',c,p,view='f',hat='helm',hc='#F2C94C',pants='#2E2418',rim='#FFE9A8')+C(x,218,1.300,'#FFFBE0')+glow(x,218,7,'#FFF6C0',.8) for x,c,p in((38,'#E8783A','stand'),(54,'#8A5A3A','up'),(70,'#C8703A','stand'),(86,'#5E6A5A','stand'),(102,'#E8783A','up'),(118,'#8A5A3A','stand'),(134,'#C8703A','up'),(150,'#5E6A5A','stand'),(164,'#E8783A','stand'))])
refait('ob8','c_elles',lambda t:sans(t,"at(100,208,1.200,omb(26,3)","at(150,208,1,R(-16",""))
aj('c_elles',*[fig(x,y,h,l,c,p,view='b',hs=s,hair=r_,rim='#FFF6E8') for x,y,h,l,c,p,s,r_ in((88,186,37,'dress','#7A2A5E','stand','bun','#2A1218'),(100,183,38,'lab','#F4F1E8','stand','bob','#3A1E14'),(113,186,37,'dress','#4A3A7A','stand','long','#5A2E1A'))])
refait('ob7','sp08',lambda t:sans(t,"*[at(x,y,1.150,E(0,0,4,8","\0",")") if 0 else t[:t.index(",*[at(x,y,1.150,E(0,0,4,8")]+")")
aj('sp08',pfig(100,208,30,'short','#2E9A5A','run',pants='#C8302E',sk=4,hair='#14100E',hs='crop',shoes='#5A3A28',rim='#FFD98A'))
import json
json.dump({k:sc0.norm(v) for k,v in O.items()},open('/tmp/fz/tout.json','w'),ensure_ascii=False)
F=list(dict.fromkeys(FAITS));open('/tmp/fz/qf','w').write(','.join(F));print(len(O),len(F))
