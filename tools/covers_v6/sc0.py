from fin import *
S=lambda *a:''.join(a)
O={}
def cov(k,c0,c1,*b): O[k]=cover(c0,c1,*b)
def salle(w,f,m=0,y=192,mot=None,sol='p',lam=1,o=.35):
    s=R(0,0,200,y,w)+papier(y-(34 if lam else 0),mot or lt(w,.18),m,o)+(boiser(y-34,y,dk(w,.25),5) if lam else R(0,y-4,200,4,dk(w,.4)))
    return s+(planches(y,f) if sol=='p' else carrel(y,f,lt(f,.16)) if sol=='c' else R(0,y,200,302-y,f))
def bureau(x0,x1,y,c,h=60,plein=1,d=7):
    w=x1-x0
    s=E((x0+x1)/2,y+h+1,w*.55,5,'#000',.25)
    s+=(R(x0+3,y+d,w-6,h-d,dk(c,.22))+S(*[R(x0+8+i*(w-16)/2,y+d+6,(w-22)/2,h-d-14,dk(c,.38),1) for i in(0,1)])) if plein else S(*[R(x,y+d,5,h-d,dk(c,.35)) for x in(x0+4,x1-9)])
    return s+R(x0,y,w,d,c,1)+R(x0,y,w,2,lt(c,.3),1)
def lampe(x,y,s=1,c='#2E6A4A',g='#FFE9A8'): return glow(x+2,y-18*s,46*s,g,.7)+at(x,y,s,R(-8,-3,16,3,'#2A1A10',1),L('M0 -2 V-22','#C99A3E',2.200),P('M-13 -20 Q-10 -33 0 -33 Q10 -33 13 -20Z',c),P('M3 -33 Q10 -32 13 -20 H5Z',lt(c,.2)),E(0,-20,13,2.500,'#FFF6D8'))
def lampad(x,y,h=150,c='#1E1A20',g='#FFE9A0'): return glow(x,y-h-6,54,g,.8)+R(x-2,y-h,4,h,c)+P(f'M{x-9} {y-h} H{x+9} L{x+12} {y-h-22} H{x-12}Z','#FFF3C8')+P(f'M{x-14} {y-h-22} H{x+14} L{x} {y-h-32}Z',c)+R(x-7,y-7,14,7,c,1)
def suspension(x,y,c='#2A2A2E',g='#FFF0C0',l=120): return R(x-.8,0,1.600,y-10,c)+poly([(x-12,y),(x+12,y),(x+12+l*.45,y+l),(x-12-l*.45,y+l)],g,.16)+P(f'M{x-14} {y} Q{x-10} {y-13} {x} {y-13} Q{x+10} {y-13} {x+14} {y}Z',c)+E(x,y,14,2.500,g)+glow(x,y+4,40,g,.6)
def cadreV(x,y,w,h,*b): # fenêtre
    return R(x-4,y-4,w+8,h+8,'#2A1E1A',1)+clip(f'M{x} {y}h{w}v{h}h-{w}Z',*b)+L(f'M{x+w/2} {y}v{h} M{x} {y+h*.42:.0f}h{w}','#2A1E1A',2.200)+R(x-7,y+h+3,w+14,4,'#3E2E26',1)
def nuit(x,y,w,h,lune=1): return cadreV(x,y,w,h,fill(f'M{x} {y}h{w}v{h}h-{w}Z',(0,'#101C44'),(1,'#3A4E8A')),moon(x+w*.7,y+h*.24,min(w,h)*.11) if lune else '',ville(y+h+2,'#0C1430',h=(h*.2,h*.55)))
def jour(x,y,w,h,c0='#7AB0D8',c1='#F4E2C0',v='#8AA0B8'): return cadreV(x,y,w,h,fill(f'M{x} {y}h{w}v{h}h-{w}Z',(0,c0),(1,c1)),skyline(y+h+2,v,7,None,h*.2,h*.6,12,26))
def camera(x,y,s=1,c='#22222A',mx=1): return at(x,y,s,L('M0 -44 L-15 0 M0 -44 L15 0 M0 -44 V0',c,3),R(-16,-66,28,22,lt(c,.08),2),P('M-16 -60 L-27 -66 V-46 L-16 -51Z',lt(c,.2)),C(-9,-75,9.500,lt(c,.14)),C(9,-75,9.500,lt(c,.14)),C(-9,-75,3,'#8A8A94'),C(9,-75,3,'#8A8A94'),R(5,-61,4,4,'#FF4A3A',1),mx=mx)
def papierm(x,y,s=1,r=0,t=5): return at(x,y,s,R(-6,-8,12,16,'#F6EFDC',.6),L(''.join(f'M-4 {-5+i*2.600:.1f} h{8 if i%3 else 5} ' for i in range(t)),'#8A8070',.8),r=r)
def ecran(x,y,s,*b,c='#22262E'): return at(x,y,s,R(-20,-30,40,26,c,2),R(-18,-28,36,22,'#0E1A22',1),*b,P('M-5 -4 H5 L8 0 H-8Z',dk(c,.2)))
def rayB(w): return ''
def velo(x,y,s,c,mx=1,cadre_='#2A2A34'): # vélo et coureur de profil vers la droite
    wh=lambda a:C(a,-13,12.500,'none',e=f'stroke="{cadre_}" stroke-width="2"')+C(a,-13,1.600,cadre_)+L(''.join(f'M{a} -13 L{a+12*math.cos(t):.1f} {-13+12*math.sin(t):.1f} ' for t in [i*math.pi/4 for i in range(8)]),cadre_,.4,.6)
    return wh,cadre_
def palmier(x,y,h,c,s=1,b=.12): 
    X=x+h*b;Y=y-h;f=''
    for a,l in((-168,.42),(-140,.44),(-105,.36),(-70,.36),(-38,.44),(-8,.42),(20,.34),(158,.34)):
        r=math.radians(a);l*=h**.5*7.2*s;ex,ey=X+l*math.cos(r),Y+l*math.sin(r)+l*.38;mx,my=X+l*.55*math.cos(r),Y+l*.62*math.sin(r)-l*.06
        f+=P(f'M{X:.1f} {Y:.1f} Q{mx:.1f} {my-3:.1f} {ex:.1f} {ey:.1f} Q{mx:.1f} {my+l*.2:.1f} {X:.1f} {Y+2:.1f}Z',c if a%4 else lt(c,.12))
    return P(f'M{x-h*.035:.1f} {y} Q{x+h*.01:.1f} {y-h*.55:.1f} {X-1.5:.1f} {Y:.1f} H{X+1.500:.1f} Q{x+h*.07:.1f} {y-h*.5:.1f} {x+h*.035:.1f} {y}Z',dk(c,.35))+f
def tabl(x,y,w,h,*b,c='#C99A3E'): return R(x,y,w,h,c,1)+R(x+2,y+2,w-4,h-4,dk(c,.4))+clip(f'M{x+3.500} {y+3.500}h{w-7}v{h-7}h-{w-7}Z',*b)
def paysage(x,y,w,h,a='#E9C48A',b='#6A8A6A',c='#3E5E4A'): return tabl(x,y,w,h,R(x,y,w,h,a),C(x+w*.7,y+h*.3,h*.08,'#FFF6DC'),P(f'M{x} {y+h*.6} Q{x+w*.3} {y+h*.4} {x+w*.6} {y+h*.6} T{x+w} {y+h*.55} V{y+h} H{x}Z',b),P(f'M{x} {y+h*.8} Q{x+w*.4} {y+h*.62} {x+w} {y+h*.82} V{y+h} H{x}Z',c))
def portr(x,y,w,h,f='#5A3A3A',v='#8A3A3A',**k): return tabl(x,y,w,h,R(x,y,w,h,f),P(f'M{x+w*.12} {y+h} Q{x+w*.16} {y+h*.68} {x+w*.5} {y+h*.66} Q{x+w*.84} {y+h*.68} {x+w*.88} {y+h}Z',v),hd(x+w*.5,y+h*.7,h/42,**k))
def micro(x,y,h,c='#1A1A22'): return R(x-9,y-3,18,3,c,1)+L(f'M{x} {y-3} V{y-h}',c,1.800)+at(x,y-h,1,E(0,-4,3.200,5,'#C3CBDA'),L('M-3 -5 H3 M-2.800 -2 H2.800','#5A647A',.7),R(-3,0,6,2.500,c,1))
def foule(y,c,rim,**k): return tetes(y,c,rim,**k)
def table(x0,x1,y,c,h=50): return bureau(x0,x1,y,c,h,0)
def loup(x,y,s,c,mx=1): return at(x,y,s,L('M-17 -16 L-20 -8 L-18 0 M-12 -16 L-13 -7 L-11 0',dk(c,.3),3.600),L('M12 -16 V0 M17 -17 L18 0',dk(c,.15),3.600),P('M-22 -28 Q-34 -26 -36 -8 Q-28 -14 -20 -18Z',dk(c,.12)),P('M-22 -30 Q-10 -33 6 -32 L16 -40 L20 -38 L22 -46 L25 -39 L28 -45 L30 -37 L40 -31 Q40 -28 36 -27 L28 -26 Q24 -14 16 -13 Q4 -12 -8 -15 Q-20 -14 -22 -30Z',c),P('M-8 -15 Q4 -12 16 -13 Q24 -14 28 -26 Q16 -18 -8 -15Z',lt(c,.18)),C(30,-34,1.300,'#F2C94C'),C(39.500,-30.500,1.200,'#0A0A10'),mx=mx)
SOL=lambda x,y,h,c='#3A4A6A',hat='kepi',hb='#A8282A',side=1,po='stand',rim='#FFE9C0',fus=1,**k:fig(x,y,h,'uni',c,po,hat=hat,hb=hb,rim=rim,side=side,prop=(L('M9 -92 L13 -40 M13 -40 L15 -28','#2A1A10',2.600) if fus else ''),**k)

from fig import limb,shoe,mix,hd as _hd
def cycliste(x,y,s,c,cu='#1E1A26',cadre_='#2EB0A0',sk='#D9A07A',rim='#FFF3D8',mx=1,**k):
    shi=mix(sk,rim,.35);ds=mix(sk,'#2A1020',.3);hi=mix(c,rim,.2)
    jb=lambda K,F,a,b,cc:limb([(-10,-51),K,F],(6,4.600,3.400,2.200),a,b)+limb([(-10,-51),((K[0]-10)*.5+0,(K[1]-51)*.5)] if 0 else [(-10,-51),(-10+(K[0]+10)*.68,-51+(K[1]+51)*.68)],(6.400,6),cc,mix(cc,rim,.15))+shoe((F[0],F[1]),'#F4F1E8','#FFFFFF',1,'s',r=0)
    roue=lambda a:C(a,-17,15.500,'none',e='stroke="#16141C" stroke-width="2.400"')+L(''.join(f'M{a-15*math.cos(t):.1f} {-17-15*math.sin(t):.1f} L{a+15*math.cos(t):.1f} {-17+15*math.sin(t):.1f}' for t in [i*math.pi/6 for i in range(6)]),'#8A94A8',.5,.8)+C(a,-17,1.800,'#8A94A8')
    return at(x,y,s,E(0,0,46,3.500,'#000',.3),roue(-27),roue(27),jb((13,-46),(4,-25),ds,None,dk(cu,.3)),limb([(12,-79),(22,-68),(25,-53)],(3.800,3,2.300),ds,sk),
      L('M-27 -17 L-11 -40 L17 -41 L0 -17 L-12 -46 M-27 -17 H0 M17 -41 L27 -17 M17 -41 L15.500 -49 H23 q6 1 4 8',cadre_,2.300),C(0,-17,4,'none',e='stroke="#D9DCE4" stroke-width="1.600"'),R(-19,-48.500,14,3,'#16141C',1.500),
      jb((6,-33),(1,-9),sk,shi,cu),limb([(-11,-52),(-6,-66),(5,-76),(13,-79)],(7,7.500,7.800,5.500),c,hi,cap=False),limb([(12,-79),(19,-79)],(3,2.800),ds,sk,cap=False),_hd(17.500,-77,1,'s',sk=sk,rim=rim,r=14,cou=0,**k),
      limb([(11,-77),(20,-65),(26,-52)],(4.200,3.200,2.300),sk,shi),limb([(11,-77),(16,-70)],(4.800,4.600),c,hi),mx=mx)
