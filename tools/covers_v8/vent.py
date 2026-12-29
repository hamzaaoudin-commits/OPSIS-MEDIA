# Superman : tissu calculé (ondulation souple, plis ombrés) au-dessus d'une ville art déco en plans successifs
import os,math
ICI=os.path.dirname(os.path.abspath(__file__))
exec(compile(open(ICI+'/five.py').read().split("# ------------------------------------------------------------ Let")[0],ICI+'/five.py','exec'))
N=60
def pt(t,u):
    """t : du cou (0) au bout (1) ; u : bord haut (-1) au bord bas (1)"""
    cx=30+152*t; cy=58+76*t**1.15+17*math.sin(t*math.pi*2.3)*t**.6
    w=13+54*t**.8
    vague=9*math.sin(t*math.pi*3.4-u*1.9)*t**.8
    return (cx-8*u*t, cy+u*w+vague)
def fin(u): return .86+.16*abs(math.sin((u+1)*math.pi*1.25))**.6-.04*u
def courbe(u,a=0,b=1):
    b=min(b,fin(u)); return [pt(a+(b-a)*i/N,u) for i in range(N+1)]
def ourlet(u1,u2): return [pt(fin(u1+(u2-u1)*i/24),u1+(u2-u1)*i/24) for i in range(25)]
def d(pts): return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
def bande(u1,u2,c,o=1,a=0): return P(d(courbe(u1,a)+ourlet(u1,u2)+courbe(u2,a)[::-1])+'Z',c,o)
def cape_v():
    g,u=lin((0,'#C8101C'),(.45,'#F0302C'),(.7,'#C9121F'),(1,'#F4453A'),v=(0,0,1,0))
    s=g+bande(-1,1,u)
    # plis : creux sombres et crêtes claires, fondus
    for a,b,c,o,deb in((-.55,-.25,'#8E0814',.55,.12),(-.45,-.34,'#6A030D',.6,.25),(.12,.55,'#8E0814',.6,.08),(.26,.42,'#5C020B',.65,.2),
                       (-.86,-.68,'#FF6A50',.55,.1),(-.1,.04,'#FF5A46',.6,.15),(.68,.8,'#FF5A46',.45,.3),(.82,1,'#7A0611',.8,.0)):
        s+=bande(a,b,c,o,deb)
    s+=L(d(courbe(-1)),'#FF9E84',1.8)+L(d(courbe(1)),'#4A0208',1.2,.7)
    s+=L(d(ourlet(-1,1)),'#FF8A70',1.2,.8)
    x,y=pt(0,0)
    # col rabattu et attaches
    s+=P(f'M{x-4} {y-19} C{x+14} {y-20} {x+26} {y-10} {x+30} {y-2} C{x+18} {y-4} {x+12} {y-2} {x+6} {y+1} C{x+12} {y+4} {x+18} {y+8} {x+28} {y+9} C{x+22} {y+18} {x+10} {y+22} {x-4} {y+20} C{x+6} {y+8} {x+6} {y-8} {x-4} {y-19}Z','#A10B17')
    s+=L(f'M{x-4} {y-19} C{x+14} {y-20} {x+26} {y-10} {x+30} {y-2} M{x+28} {y+9} C{x+22} {y+18} {x+10} {y+22} {x-4} {y+20}','#FF8A70',1.4)
    s+=C(x-1,y-17,3.6,'#F2C45A')+C(x-1,y+18,3.6,'#F2C45A')+L(f'M{x-1} {y-17} Q{x-17} {y} {x-1} {y+18}','#F2C45A',1.5)
    return s
def immeuble(x,w,top,c,bord):
    s=R(x,top,w,300-top,c)+R(x+w*.16,top-9,w*.68,10,c)+R(x+w*.34,top-17,w*.32,9,c)+L(f'M{x+w/2} {top-17} V{top-32}',c,1.3)
    r=random.Random(int(x*13+w))
    for k in range(int(w/7)):
        y=top+8+r.uniform(0,20)
        while y<290:
            h=r.uniform(4,14)
            if r.random()<.35: s+=R(round(x+3+k*7,1),round(y,1),1.8,round(h,1),'#FFD890',0,.55)
            y+=h+r.uniform(4,10)
    return s+L(f'M{x} {top} V300 M{x+w*.16} {top-9} V{top}',bord,.9,.7)
def ville_(c1,c2,c3,b1,b2,lum,brume):
    r=random.Random(12); s=''
    for x,w,t in((0,20,188),(18,16,206),(36,24,170),(62,18,196),(82,28,150),(112,18,190),(132,26,166),(160,18,198),(180,22,178)): s+=immeuble(x,w,t,c1,b1)
    s+=fill('M0 190H200V240H0Z',(0,brume,0),(1,brume,.55))
    for x,w,t in((-6,28,222),(26,22,206),(52,30,232),(98,24,214),(126,30,228),(172,34,212)): s+=immeuble(x,w,t,c2,b2)
    s+=R(0,252,200,48,c3)
    for x,w,t in((-4,34,250),(32,26,262),(62,40,244),(108,30,258),(142,28,248),(172,32,260)):
        s+=R(x,t,w,300-t,c3)
        for k in range(int(w*(300-t)/170)):
            s+=R(x+3+r.randrange(int((w-5)/5))*5,t+5+r.randrange(int((300-t-12)/6))*6,2,3,lum,0,.85)
    return s
def etq(x,y):
    return L(f'M{pt(.62,1)[0]:.1f} {pt(.62,1)[1]:.1f} Q{x-30} {y-26} {x-24} {y-9}','#F4E9D0',.9)+at(x,y,1,G('rotate(-8)',R(-30,-12,62,30,'#000',2,.35),R(-34,-16,62,30,'#F6EEDA',2),C(-26,-8,2.4,'#5A2A2A'),texte2(1,6,'130 $',18,'#B8202A',.5)))
W={}
W['a']=cover('#2E2560','#12081C', fill('M0 0H200V300H0Z',(0,'#1D1E52'),(.4,'#7A3E78'),(.68,'#F27A50'),(1,'#FFC878')),
    stars(20,44,4), glow(100,190,110,'#FFD890',.8), C(100,192,46,'#FFE6AE'),
    ville_('#7A3A68','#3E1A4C','#160A24','#F0A080','#A0587E','#FFD27A','#FFB070'),
    cape_v(), etq(70,192), bas(250))
W['b']=cover('#0B1540','#04040C', fill('M0 0H200V300H0Z',(0,'#050A24'),(.55,'#1C2F6E'),(1,'#3E62A8')),
    stars(70,150,9), glow(140,82,90,'#C8D8FF',.35), moon(140,80,44),
    ville_('#22336C','#121C48','#060920','#6C8CD8','#3C54A0','#FFD870','#6A90E0'),
    cape_v(), etq(70,192), bas(250))
for k,s in list(W.items()):
    for n,i in enumerate(sorted(set(re.findall(r'\bid="([^"]+)"',s)),key=len,reverse=True)):
        s=re.sub(r'(id="|url\(#|href="#)'+re.escape(i)+r'(["\)])',lambda t:f'{t[1]}w{k}_{n}{t[2]}',s)
    W[k]=s
json.dump(W,open(ICI+'/vent.json','w'),ensure_ascii=False);print(list(W))
