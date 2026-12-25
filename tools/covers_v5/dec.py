# Finitions : sols, premiers plans, murs, lumières. Repère 200x300. Le titre couvre le bas (y>250), la zone à habiller est 190-255.
import math,random
from lib import *
from fig import *
def lt(c,t=.2): return mix(c,'#FFFFFF',t)
def dk(c,t=.3): return mix(c,'#000000',t)
def f1(v): return f'{v:.1f}'
def pp(x,k,y,vx,H=300): return vx+(x-vx)*k   # k: 0 horizon -> 1 bas
def rows(y,n,p=1.8): return [y+(300-y)*(i/n)**p for i in range(n+1)]
def planches(y,c,vx=100,n=11,sp=None,o=1,seed=1,joints=1):
    """parquet en perspective"""
    r=random.Random(seed);s='';W=430;d=(300-y);K=lambda yy:.34+.66*(yy-y)/d
    X=[vx-W/2+W*i/n for i in range(n+1)];ry=rows(y,6,1.5)
    for i in range(n):
        for j in range(6):
            a,b=ry[j],ry[j+1]
            q=[(vx+(X[i]-vx)*K(a),a),(vx+(X[i+1]-vx)*K(a),a),(vx+(X[i+1]-vx)*K(b),b),(vx+(X[i]-vx)*K(b),b)]
            if max(p[0] for p in q)<0 or min(p[0] for p in q)>200: continue
            t=r.choice([-.16,-.08,0,.05,.1,.16]);s+=poly(q,lt(c,t) if t>0 else dk(c,-t))
    s+=L(''.join(f'M{vx+(x-vx)*K(y):.1f} {y} L{vx+(x-vx)*1:.1f} 300' for x in X),dk(c,.5),1,.8)
    return s if o==1 else G('translate(0 0)',s,o=o)
def carrel(y,c1,c2,vx=100,n=8,o=1):
    s='';d=300-y;K=lambda yy:.34+.66*(yy-y)/d;W=440;ry=rows(y,7,1.7);p1='';
    for i in range(n):
        for j in range(7):
            if (i+j)%2: continue
            a,b=ry[j],ry[j+1];x0=vx-W/2+W*i/n;x1=x0+W/n
            p1+=f'M{vx+(x0-vx)*K(a):.1f} {a:.1f} L{vx+(x1-vx)*K(a):.1f} {a:.1f} L{vx+(x1-vx)*K(b):.1f} {b:.1f} L{vx+(x0-vx)*K(b):.1f} {b:.1f}Z'
    return R(0,y,200,300-y,c1,o=o)+P(p1,c2,o)
def paves(y,c,seed=2,o=1,h0=5):
    """pavés en rangs, plus grands vers le bas"""
    r=random.Random(seed);s=R(0,y,200,300-y,dk(c,.45),o=o);yy=y+1;h=h0;D={}
    while yy<300:
        w=h*2.1;x=-r.uniform(0,w)
        while x<200:
            ww=w*r.uniform(.8,1.2);t=r.choice([-.14,-.07,0,.07,.13]);k=lt(c,t) if t>0 else dk(c,-t)
            D[k]=D.get(k,'')+f'M{x+h*.25:.1f} {yy:.1f} H{x+ww-h*.4:.1f} q{h*.25:.1f} 0 {h*.25:.1f} {h*.3:.1f} V{yy+h*.7:.1f} q0 {h*.2:.1f} {-h*.25:.1f} {h*.2:.1f} H{x+h*.25:.1f} q{-h*.25:.1f} 0 {-h*.25:.1f} {-h*.2:.1f} V{yy+h*.3:.1f} q0 {-h*.3:.1f} {h*.25:.1f} {-h*.3:.1f}Z';x+=ww
        yy+=h+h*.12;h*=1.17
    return s+''.join(P(v,k,o) for k,v in D.items())
def herbe(y,c,seed=3,n=70,big=1,o=1):
    """touffes d'herbe qui grandissent vers le bas"""
    r=random.Random(seed);D={}
    for i in range(n):
        t=(i/n)**.8;yy=y+(296-y)*t;h=(4+14*t)*big*r.uniform(.7,1.25);x=r.uniform(-5,205);k=lt(c,r.choice([.04,.12,.2])*(1-t*.6)) if r.random()<.6 else dk(c,r.choice([.12,.25,.4]))
        D[k]=D.get(k,'')+''.join(f'M{x+dx*h*.12-h*.05:.1f} {yy:.1f} Q{x+dx*h*.2:.1f} {yy-h*.6:.1f} {x+dx*h*.42:.1f} {yy-h*(1-abs(dx)*.12):.1f} Q{x+dx*h*.26+h*.06:.1f} {yy-h*.5:.1f} {x+dx*h*.12+h*.07:.1f} {yy:.1f}Z' for dx in(-2,-1,0,1,2))
    return ''.join(P(v,k,o) for k,v in D.items())
def eau(y,c,hi=None,seed=4,n=60,o=.55,cx=None,w=200):
    """reflets allongés, denses et de plus en plus larges"""
    r=random.Random(seed);hi=hi or lt(c,.45);a='';b=''
    for i in range(n):
        t=r.random()**.75;yy=y+3+(294-y)*t;l=(5+26*t)*r.uniform(.5,1.2);x=(r.uniform(-10,205) if cx is None or r.random()<.45 else r.gauss(cx,10+26*t));h=.6+2.300*t
        q=f'M{x-l/2:.1f} {yy:.1f} Q{x:.1f} {yy-h:.1f} {x+l/2:.1f} {yy:.1f} Q{x:.1f} {yy+h:.1f} {x-l/2:.1f} {yy:.1f}Z'
        if r.random()<.5: a+=q
        else: b+=q
    return P(a,hi,o)+P(b,dk(c,.35),o*.9)
def vagues(y,c,n=5,seed=5,o=1,amp=5):
    """rangs de vagues crêtées au premier plan"""
    r=random.Random(seed);s=''
    for i in range(n):
        t=i/n;yy=y+(300-y)*t**1.15+3;a=amp*(.5+t);w=26+30*t;x=-w*r.random();d=f'M{x:.1f} {yy:.1f}';e=''
        while x<204: d+=f' q{w*.3:.1f} {-a:.1f} {w*.5:.1f} {-a*.9:.1f} q{w*.12:.1f} {a*.9:.1f} {w*.5:.1f} {a*.9:.1f}';e+=f'M{x+w*.12:.1f} {yy-a*.62:.1f} q{w*.2:.1f} {-a*.42:.1f} {w*.38:.1f} {-a*.3:.1f}';x+=w
        k=mix(lt(c,.16),dk(c,.55),t);s+=P(d+' V302 H-10 Z',k,o)+L(e,lt(c,.6),.8+t,.55)
    return s
def neige(y,c='#DCE6F4',seed=6,n=5,o=1,som='#4A5E86'):
    """congères successives avec ombres et brillances"""
    r=random.Random(seed);s=''
    for i in range(n):
        t=i/n;yy=y+(300-y)*t+6;a=6+9*t;x0=r.uniform(-60,0);k=mix(c,som,.10+t*.62)
        s+=P(f'M-10 {yy+a:.0f} Q{40+x0:.0f} {yy-a:.0f} {90+x0/2:.0f} {yy+a*.3:.0f} T{170+x0/3:.0f} {yy:.0f} T215 {yy+a*.4:.0f} V302 H-10Z',k,o)+L(f'M{r.uniform(5,120):.0f} {yy+a*1.200:.0f} q14 -4 30 0',lt(k,.4),1,.7)
    q=''.join(f'M{r.uniform(0,200):.0f} {r.uniform(y+10,280):.0f} h.1' for _ in range(34));return s+L(q,'#FFFFFF',1.300,.7)
def sable(y,c,seed=7,n=11,o=.6):
    r=random.Random(seed);a='';b=''
    for i in range(n):
        t=(i/n)**1.2;yy=y+(298-y)*t+4;x=r.uniform(-60,60);w=60+90*t;h=2+5*t
        a+=f'M{x:.0f} {yy:.1f} q{w*.25:.0f} {-h:.1f} {w*.5:.0f} 0 t{w*.5:.0f} 0 t{w*.4:.0f} 0';b+=f'M{x:.0f} {yy+1.600+t:.1f} q{w*.25:.0f} {-h:.1f} {w*.5:.0f} 0 t{w*.5:.0f} 0 t{w*.4:.0f} 0'
    return L(a,lt(c,.35),1,o)+L(b,dk(c,.35),1.200,o)
def bitume(y,c,seed=8,ligne=None,flaques=2,refl=None,o=1):
    r=random.Random(seed);s=''
    s+=L(''.join(f'M{r.uniform(0,200):.0f} {y+(296-y)*r.random()**.8:.0f} h{r.uniform(.2,2.600):.1f}' for _ in range(120)),lt(c,.28),1,.5)+L(''.join(f'M{r.uniform(0,200):.0f} {y+(296-y)*r.random()**.8:.0f} h{r.uniform(.2,2.600):.1f}' for _ in range(70)),dk(c,.5),1.300,.6)
    for i in range(flaques):
        x=r.uniform(20,180);yy=y+(250-y)*r.uniform(.35,.95);w=r.uniform(18,34);s+=P(f'M{x-w:.0f} {yy:.0f} Q{x-w*.6:.0f} {yy-5:.0f} {x:.0f} {yy-3.500:.0f} T{x+w:.0f} {yy:.0f} Q{x+w*.3:.0f} {yy+6:.0f} {x-w*.4:.0f} {yy+4.500:.0f} Q{x-w*.9:.0f} {yy+4:.0f} {x-w:.0f} {yy:.0f}Z',refl or lt(c,.22),.55)+L(f'M{x-w*.5:.0f} {yy:.0f} h{w*.5:.0f} M{x+w*.1:.0f} {yy+2:.0f} h{w*.4:.0f}','#FFFFFF',.9,.45)
    s+=L(f'M{r.uniform(0,60):.0f} 300 l12 -16 l-4 -9 l13 -14 l-2 -9 M{r.uniform(130,190):.0f} 300 l-9 -15 l6 -10 l-10 -15',dk(c,.6),1,.7)
    if ligne: s+=''.join(poly([(97.500-t*3,y+(300-y)*a),(102.500+t*3,y+(300-y)*a),(103+t*5,y+(300-y)*b),(97-t*5,y+(300-y)*b)],ligne,.8) for t,a,b in((.2,.08,.2),(.6,.32,.52),(1.2,.7,1)))
    return s
def tapis(y,c,g='#E0B45A',x0=62,x1=138,o=1,motif=1):
    """tapis ou allée en perspective, bordure et motif"""
    vx=(x0+x1)/2;d=300-y;w=(x1-x0)/2;K=lambda yy:1+1.35*(yy-y)/d;A=lambda f,yy:(vx+w*f*K(yy),yy)
    s=poly([A(-1,y),A(1,y),A(1,300),A(-1,300)],c,o)+poly([A(.2,y),A(1,y),A(1,300),A(.2,300)],dk(c,.18),o*.7)
    for f in(-.86,.86): s+=L(f'M{A(f,y)[0]:.1f} {y} L{A(f,300)[0]:.1f} 300',g,1.500,.85)
    if motif:
        yy=y+5
        while yy<296:
            k=K(yy);h=5*k;s+=P(f'M{vx} {yy:.1f} L{vx+w*.42*k:.1f} {yy+h:.1f} L{vx} {yy+2*h:.1f} L{vx-w*.42*k:.1f} {yy+h:.1f}Z','none',.6,f'stroke="{g}" stroke-width="{.7+k*.4:.1f}"')+C(round(vx,1),round(yy+h,1),round(1*k,1),g,.7);yy+=2*h+4
    return s
def bois(y,c,seed=9,o=1,bord=1):
    """plateau de table : veines longues et bord éclairé"""
    r=random.Random(seed);s=(R(0,y,200,2.500,lt(c,.35))+R(0,y+2.500,200,3,dk(c,.35))) if bord else ''
    for i in range(16):
        yy=y+9+(290-y)*(i/16)+r.uniform(-2,2);s+=L(f'M{r.uniform(-30,60):.0f} {yy:.0f} q{r.uniform(20,40):.0f} {r.uniform(-4,4):.0f} {r.uniform(50,80):.0f} 0 t{r.uniform(40,90):.0f} {r.uniform(-2,2):.0f}',lt(c,.2) if i%2 else dk(c,.4),r.uniform(.6,1.500),.7)
    for x,yy in((r.uniform(20,80),y+(285-y)*.42),(r.uniform(120,180),y+(285-y)*.66)): s+=E(round(x),round(yy),7,3,'none',.7,f'stroke="{dk(c,.45)}" stroke-width="1.200"')+E(round(x),round(yy),3,1.200,dk(c,.5),.8)
    return s
def terre(y,c,seed=10,n=26,o=1):
    r=random.Random(seed);s=''
    for i in range(n):
        t=r.random()**.8;yy=y+6+(290-y)*t;w=(2.500+8*t)*r.uniform(.6,1.200);x=r.uniform(0,200);k=lt(c,.12) if i%3 else dk(c,.3)
        s+=P(f'M{x-w:.1f} {yy:.1f} L{x-w*.6:.1f} {yy-w*.6:.1f} L{x+w*.2:.1f} {yy-w*.75:.1f} L{x+w:.1f} {yy-w*.1:.1f} L{x+w*.7:.1f} {yy+w*.25:.1f} H{x-w*.7:.1f}Z',k,o)+P(f'M{x-w*.6:.1f} {yy-w*.6:.1f} L{x+w*.2:.1f} {yy-w*.75:.1f} L{x+w*.1:.1f} {yy-w*.3:.1f} L{x-w:.1f} {yy:.1f}Z',lt(k,.18),o)
    return L(''.join(f'M{r.uniform(0,190):.0f} {r.uniform(y+4,292):.0f} q8 -2 {r.uniform(9,24):.0f} 0' for _ in range(26)),dk(c,.4),1.200,.6)+s
def halo(x,y,rx,c='#FFE2A0',a=.4,ry=None): return glow(x,y,rx,c,a,ry=ry or rx*.28)
# ---- premiers plans
def tetes(y,c,rim=None,seed=None,n=7,s=1,o=1):
    """public vu de dos, au premier plan : têtes, coiffures et épaules différentes"""
    r=random.Random(seed or f'{y}{c}{rim}');q='';st_=200/n
    for i in range(n):
        x=st_*(i+.5)+r.uniform(-4,4);yy=y+r.uniform(-5,6);k=s*r.uniform(.92,1.12);t=r.randrange(6);cc=lt(c,r.uniform(.08,.2))
        b=P('M-25 60 Q-25 22 -12 16 L-4.500 13 V7 H4.500 V13 L12 16 Q25 22 25 60Z',cc)+E(0,-2,8.500,10.500,cc)+E(-8.600,-1,1.600,2.600,cc)+E(8.600,-1,1.600,2.600,cc)
        b+={0:P('M-9 0 Q-11 -15 0 -15 Q11 -15 9 0 Q6 6 0 5 Q-6 6 -9 0Z',dk(cc,.25)),1:P('M-10 -2 Q-12 -16 0 -16 Q12 -16 10 -2 Q13 12 9 20 Q0 23 -9 20 Q-13 12 -10 -2Z',dk(cc,.25)),2:P('M-10 -8 Q-9 -18 0 -18 Q9 -18 10 -8Z',dk(cc,.3))+P('M-18 -7 Q0 -11 18 -7 Q14 -3 0 -4 Q-14 -3 -18 -7Z',dk(cc,.3)),3:C(0,-16,4.500,dk(cc,.25))+P('M-9 0 Q-11 -14 0 -14 Q11 -14 9 0 Q0 3 -9 0Z',dk(cc,.25)),4:P('M-12 2 Q-15 -17 0 -18 Q15 -17 12 2 Q7 8 0 7 Q-7 8 -12 2Z',dk(cc,.25)),5:''}[t]
        if rim: b+=P('M4 -12.500 Q10 -9 8.600 3 Q8 8 5 9.500 Q8 0 4 -12.500Z',rim,.45)+P('M5 13 L12 16 Q25 22 25 60 H19 Q19 24 5 13Z',rim,.35)
        q+=at(round(x,1),round(yy,1),round(k,2),b)
    return q if o==1 else G('translate(0 0)',q,o=o)
def feuil(x,y,s,c,r=0,mx=1,n=7):
    """palme / fougère"""
    b=L('M0 0 Q18 -26 52 -34',dk(c,.3),1.600)
    for i in range(n):
        t=(i+1)/(n+.5);px=52*t;py=-34*t-10*math.sin(t*3.1);l=20*(1-t*.55);b+=P(f'M{px:.1f} {py:.1f} q{l*.15:.1f} {-l*.7:.1f} {l*.75:.1f} {-l*.95:.1f} q{-l*.1:.1f} {l*.7:.1f} {-l*.75:.1f} {l*.95:.1f}Z',c if i%2 else lt(c,.1))+P(f'M{px:.1f} {py:.1f} q{l*.6:.1f} {l*.05:.1f} {l*.95:.1f} {l*.6:.1f} q{-l*.7:.1f} {l*.05:.1f} {-l*.95:.1f} {-l*.6:.1f}Z',dk(c,.12))
    return at(x,y,s,b,r=r,mx=mx)
def branche(x,y,s,c,r=0,mx=1,f=None,seed=1):
    q=random.Random(seed);b=L('M0 0 Q30 6 58 -4 Q74 -8 92 2 M24 4 Q34 18 50 22 M58 -4 Q66 -18 82 -20',c,2.600)
    if f: b+=''.join(G(f'translate({px} {py}) rotate({q.randrange(360)})',P('M0 0 Q4 -4 10 0 Q4 4 0 0Z',f if i%2 else dk(f,.2))) for i,(px,py) in enumerate([(12,2),(20,5),(30,4),(36,14),(44,20),(50,22),(44,0),(58,-5),(66,-14),(74,-19),(82,-20),(72,-6),(84,-2),(92,2),(28,8),(60,4)]))
    return at(x,y,s,b,r=r,mx=mx)
def buisson(y,c,seed=12,n=9,h=16,o=1):
    r=random.Random(seed);d=f'M-10 302 V{y:.0f}';x=-10
    while x<210: w=r.uniform(12,26);d+=f' q{w/2:.0f} {-r.uniform(.6,1.200)*h:.0f} {w:.0f} {r.uniform(-2,2):.0f}';x+=w
    return P(d+' V302Z',c,o)
def sapins(y,c,seed=13,n=9,h=60,o=1):
    r=random.Random(seed);return ''.join(tree(round(200*(i+.5)/n+r.uniform(-8,8)),y,round(h*r.uniform(.65,1.200)),c) for i in range(n))+R(0,y-1,200,302-y,c)
def ville(y,c,win='#FFD98A',seed=14,h=(14,46),bas=1): return skyline(y,c,seed,win,h[0],h[1],12,26)+(R(0,y-1,200,302-y,c) if bas else '')
def toits(y,c,win='#FFD98A',seed=15):
    """toits et cheminées au premier plan"""
    r=random.Random(seed);s='';x=-14
    while x<200:
        w=r.uniform(30,52);h=r.uniform(12,24);yy=y+r.uniform(-4,9);k=lt(c,r.choice([0,.05,.1]))
        s+=P(f'M{x:.0f} 302 V{yy:.0f} L{x+w*.5:.0f} {yy-h:.0f} L{x+w:.0f} {yy:.0f} V302Z',k)+P(f'M{x+w*.5:.0f} {yy-h:.0f} L{x+w:.0f} {yy:.0f} V302 H{x+w*.62:.0f}Z',dk(k,.25))+R(round(x+w*.68),round(yy-h*.9),6,14,dk(k,.15))+L(f'M{x:.0f} {yy:.0f} L{x+w*.5:.0f} {yy-h:.0f} L{x+w:.0f} {yy:.0f}',lt(k,.25),1.200)
        for j in range(2):
            if r.random()<.75: s+=R(round(x+w*(.2+j*.34)),round(yy+7),6,8,win if r.random()<.7 else dk(k,.4),.6)
        x+=w-2
    return s
def rambarde(y,c,n=12,h=60): return R(-4,y,208,5,c,2)+R(-4,y+h-8,208,4,c)+''.join(R(round(200*(i+.5)/n-1.500,1),y+4,3,h-10,c) for i in range(n))
def barriere(y,c,rim=None): return ''.join(R(x,y-6,7,64,c,1)+P(f'M{x} {y-6} l3.500 -6 l3.500 6Z',c) for x in range(4,200,27))+R(-4,y+6,208,6,c)+R(-4,y+28,208,6,c)+(L(''.join(f'M{x+6.300} {y-4} V{y+58}' for x in range(4,200,27))+f'M0 {y+6} H200 M0 {y+28} H200',rim,.9,.7) if rim else '')
def feuilles(y0,y1,c='#F4ECD8',n=7,seed=16,s=1,x0=5,x1=195):
    r=random.Random(seed);return ''.join(sheet(round(r.uniform(x0,x1)),round(y0+(y1-y0)*(i+.5)/n+r.uniform(-4,4)),round(18*s*(.8+.5*i/n)),round(12*s*(.8+.5*i/n)),r.randrange(-40,40),c) for i in range(n))
def pieces(y,n=16,seed=17,c='#F2C94C',s=1):
    r=random.Random(seed);return ''.join(at(round(r.uniform(6,194)),round(y+r.uniform(0,40)),round(s*r.uniform(.8,1.300),2),E(0,1.400,6,2.600,dk(c,.45)),E(0,0,6,2.600,c),E(0,0,3.800,1.500,dk(c,.2))) for _ in range(n))
def caisse(x,y,w,h,c='#8A5A30',t=None):
    s=R(x,y-h,w,h,c)+R(x+w*.72,y-h,w*.28,h,dk(c,.22))+L(f'M{x} {y-h*.66:.1f} H{x+w} M{x} {y-h*.33:.1f} H{x+w}',dk(c,.4),1)+R(x,y-h,w,2.500,lt(c,.25))+L(f'M{x+3} {y-h+4} V{y-3} M{x+w-3} {y-h+4} V{y-3}',dk(c,.35),2.400)
    return s+(f'<text x="{x+w/2:g}" y="{y-h*.4:g}" text-anchor="middle" style="font-family:var(--disp);font-weight:900;font-size:{h*.26:.1f}px" fill="{dk(c,.65)}">{t}</text>' if t else '')
def tonneau(x,y,s=1,c='#9A5E2E'): return at(x,y,s,P('M-11 0 Q-16 -15 -11 -30 H11 Q16 -15 11 0Z',c),P('M3 0 V-30 H11 Q16 -15 11 0Z',dk(c,.25)),L('M-13.500 -7 Q0 -4 13.500 -7 M-13.500 -23 Q0 -20 13.500 -23','#C3CBDA',2),E(0,-30,11,3,lt(c,.15)),L('M-4 -28 V-1 M4 -28 V-1',dk(c,.4),.8))
def valise(x,y,s=1,c='#7A4A26'): return at(x,y,s,R(-17,-24,34,24,c,2.500),R(6,-24,11,24,dk(c,.2),2),L('M-6 -24 V-29 H6 V-24',dk(c,.4),2.400),R(-12,-24,3,24,dk(c,.45)),R(9,-24,3,24,dk(c,.45)),R(-2,-15,4,4,'#E0B45A',.5))
def livre(x,y,w,c,h=5,r=0): return at(x,y,1,R(-w/2,-h,w,h,c,.8),R(-w/2+1.500,-h+1.200,w-2,h-2.400,'#F1E7D0'),R(-w/2,-h,w*.12,h,dk(c,.2),.8),r=r)
def pile(x,y,cs,w=30,h=5,seed=1):
    r=random.Random(seed);return ''.join(livre(x+r.uniform(-3,3),y-i*h,w*r.uniform(.85,1.100),c,h) for i,c in enumerate(cs))
def bougie(x,y,s=1): return glow(x,y-30*s,22*s,'#FFD98A',.7)+at(x,y,s,E(0,0,7,2,'#6A4A26'),R(-3,-20,6,20,'#F4E9D0',1),P('M3 -20 V0 H.8 V-20Z','#D9C49E'),P('M0 -21 Q-4.500 -28 0 -36 Q4.500 -28 0 -21Z','#FFC24A'),P('M0 -22 Q-2 -26 0 -30 Q2 -26 0 -22Z','#FFF6DC'))
def verre(x,y,s=1,c='#B8322E'): return at(x,y,s,P('M-6 -24 H6 Q6 -13 0 -12 Q-6 -13 -6 -24Z','#E9F2FA',.45),P('M-5.500 -20 H5.500 Q5 -13.500 0 -13 Q-5 -13.500 -5.500 -20Z',c),R(-.7,-13,1.400,11,'#E9F2FA',o=.6),E(0,-1.500,5,1.500,'#E9F2FA',.6),L('M3.500 -22 V-17','#fff',.9,.8))
def bout(x,y,s=1,c='#2E5A3A',e='#F1E7D0'): return at(x,y,s,P('M-5 0 V-20 Q-5 -25 -2 -27 V-36 H2 V-27 Q5 -25 5 -20 V0Z',c),P('M1.500 0 V-36 H2 V-27 Q5 -25 5 -20 V0Z',dk(c,.3)),R(-5,-16,10,9,e),L('M-3.300 -19 V-3','#fff',1,.35))
def plante(x,y,s=1,c='#2E6A4A',p='#A8582E'): return ''.join(feuil(x,y-14*s,s*.55*k,c,r=a,mx=m) for a,m,k in((-20,1,1),(10,1,.8),(-20,-1,1),(10,-1,.8),(-48,1,.9)))+at(x,y,s,P('M-9 -16 H9 L7 0 H-7Z',p),P('M3 -16 H9 L7 0 H2Z',dk(p,.25)),R(-10,-18,20,4,lt(p,.1),1))
def corde(d,c='#C9A26A',w=2.400): return L(d,dk(c,.4),w+1)+L(d,c,w)+L(d,lt(c,.4),w*.35,.8,x='stroke-dasharray="2 3"')
def tache(x,y,w,c,o=.5): return E(x,y,w,w*.22,c,o)
def ombre(x,y,w,o=.4): return E(x,y,w,w*.16,'#000000',o)
def chaise(x,y,s,c,rim=None): return at(x,y,s,P('M-12 -44 Q0 -48 12 -44 V-24 Q0 -26 -12 -24Z',c),R(-14,-24,28,6,dk(c,.2),2),L('M-12 -18 V0 M12 -18 V0 M-12 -44 V-20 M12 -44 V-20',dk(c,.35),2.600),L('M-11 -44.500 Q0 -48.500 11 -44.500',rim or lt(c,.3),1.200))
def rangs(y,c,rim=None,n=2,s=1):
    """dossiers de fauteuils, de dos"""
    q=''
    for j in range(n):
        k=(1+.35*j)*s;w=27*k;x=-w*(.5 if j%2 else .1);yy=y+j*26*s
        while x<205: q+=P(f'M{x:.1f} 302 V{yy+8*k:.1f} Q{x+1*k:.1f} {yy:.1f} {x+w*.5-1:.1f} {yy:.1f} Q{x+w-3*k:.1f} {yy:.1f} {x+w-2*k:.1f} {yy+8*k:.1f} V302Z',mix(c,'#000',.12+.22*j))+L(f'M{x+2*k:.1f} {yy+6*k:.1f} Q{x+4*k:.1f} {yy+1.200*k:.1f} {x+w*.5:.1f} {yy+1.200*k:.1f} Q{x+w-5*k:.1f} {yy+1.200*k:.1f} {x+w-4*k:.1f} {yy+6*k:.1f}',rim or lt(c,.3),1.100,.8);x+=w
    return q
# ---- fonds
def briques(x0,y0,x1,y1,c,seed=18,h=9,w=20,o=1):
    r=random.Random(seed);D={};j=0;y=y0
    while y<y1:
        x=x0-(w/2 if j%2 else 0)
        while x<x1:
            if r.random()<.6: a=max(x,x0);b=min(x+w-1.200,x1);k=lt(c,.07) if r.random()<.5 else dk(c,.12);D[k]=D.get(k,'')+(f'M{a:.0f} {y:.0f} H{b:.1f} V{min(y+h-1.200,y1):.1f} H{a:.0f}Z' if b>a else '')
            x+=w
        y+=h;j+=1
    return ''.join(P(v,k,o) for k,v in D.items())
def boiser(y0,y1,c,n=5,rim=None):
    """lambris : panneaux moulurés"""
    w=200/n;s=R(0,y0,200,y1-y0,c)+R(0,y0,200,2.500,lt(c,.25))+R(0,y1-5,200,5,dk(c,.35))
    for i in range(n): s+=R(w*i+5,y0+8,w-10,y1-y0-20,dk(c,.2),1)+L(f'M{w*i+5:.1f} {y1-12} V{y0+8} H{w*(i+1)-5:.1f}',dk(c,.5),1)+L(f'M{w*i+5:.1f} {y1-12} H{w*(i+1)-5:.1f} V{y0+8}',lt(c,.2),1)
    return s
def papier(y1,c,m=0,o=.5,y0=0):
    """papier peint à motif"""
    s='';k=0
    for j in range(int((y1-y0)//26)+1):
        for i in range(9):
            x=i*25+(12 if j%2 else 0);y=y0+j*26+8
            if y>y1-6: continue
            s+=(f'M{x} {y-7} Q{x+6} {y-1} {x} {y+7} Q{x-6} {y-1} {x} {y-7}Z M{x-7} {y+3} q4 -1 5 5 q-5 1 -5 -5Z M{x+7} {y+3} q-4 -1 -5 5 q5 1 5 -5Z' if m==0 else f'M{x-2} {y-9} h1 v18 h-1Z' if m==1 else f'M{x} {y-6} L{x+5} {y} L{x} {y+6} L{x-5} {y}Z')
    return P(s,c,o)
def etagere(x,y,w,n=1,h=30,c='#5A3A22',seed=19):
    r=random.Random(seed);s='';pal=['#8E3A2A','#2E5A6A','#C99A4A','#3E5A3A','#6A3A5A','#D9C49A','#3A3A5E']
    for j in range(n):
        yy=y+j*h;s+=R(x,yy,w,h,dk(c,.5));q=x+2
        while q<x+w-5:
            b=r.uniform(3,6);a=h*r.uniform(.55,.85);k=r.choice(pal);s+=R(round(q,1),round(yy+h-2-a,1),round(b,1),round(a,1),dk(k,.15),.5)+R(round(q,1),round(yy+h-2-a+3,1),round(b,1),1.200,lt(k,.35));q+=b+.6
        s+=R(x,yy+h-2.500,w,2.500,c)
    return s+R(x-2,y-2,w+4,3,lt(c,.15))+R(x-2,y,2.500,n*h,c)+R(x+w-.5,y,2.500,n*h,dk(c,.2))
def nuages(ys,c,o=.6,seed=20):
    r=random.Random(seed);s=''
    for y,w in ys:
        x=r.uniform(-10,170);s+=P(f'M{x:.0f} {y} q{w*.08:.0f} {-w*.14:.0f} {w*.24:.0f} {-w*.1:.0f} q{w*.1:.0f} {-w*.2:.0f} {w*.3:.0f} {-w*.08:.0f} q{w*.16:.0f} {-w*.1:.0f} {w*.24:.0f} {w*.07:.0f} q{w*.16:.0f} 0 {w*.2:.0f} {w*.11:.0f}Z',c,o)
    return s
def rais(x,y,c='#FFF3CF',n=6,a0=60,a1=120,l=260,o=.1,w=5):
    return ''.join(poly([(x,y),(x+l*math.cos(math.radians(a-w/2)),y+l*math.sin(math.radians(a-w/2))),(x+l*math.cos(math.radians(a+w/2)),y+l*math.sin(math.radians(a+w/2)))],c,o) for a in [a0+(a1-a0)*i/(n-1) for i in range(n)])
def poudre(n,c='#FFE9B8',seed=21,y0=30,y1=240,o=.7,rm=1.200,x0=0,x1=200):
    r=random.Random(seed);return '<g fill="'+c+f'" opacity="{o}">'+''.join(f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(.4,rm):.1f}"/>' for _ in range(n))+'</g>'
def oiseaux(ps,c,s=1): return L(''.join(f'M{x-5*s} {y} q{2.500*s} {-3.500*s} {5*s} 0 q{2.500*s} {-3.500*s} {5*s} 0' for x,y in ps),c,1.300)
def brume(y,c,o=.35,n=3,seed=22):
    r=random.Random(seed);return ''.join(E(round(r.uniform(20,180)),y+i*9,round(r.uniform(60,110)),round(r.uniform(5,9)),c,round(o*(1-i*.2),2)) for i in range(n))
def fumee(x,y,c='#fff',s=1,o=.35): return L(f'M{x} {y} q{-8*s} {-10*s} 0 {-20*s} q{8*s} {-10*s} {-1*s} {-21*s} q{-6*s} {-9*s} {2*s} {-18*s}',c,3*s,o)
def cadre(x,y,w,h,c='#B98A3A',f='#3A4A5A',d=''): return R(x,y,w,h,c,1)+R(x+2,y+2,w-4,h-4,dk(c,.45))+R(x+3.500,y+3.500,w-7,h-7,f)+d
def fen(x,y,w,h,c0,c1,b='#1E1A1A'): return R(x-3,y-3,w+6,h+6,b,1)+fill(f'M{x} {y} h{w} v{h} h-{w}Z',(0,c0),(1,c1))+L(f'M{x+w/2} {y} V{y+h} M{x} {y+h*.45:.1f} H{x+w}',b,2)
def vign(o=.55,c='#000'):
    d,u=rad((.55,c,0),(1,c,o),c=(.5,.42,.78));return d+R(0,0,200,300,u)
def grille(y0,y1,c,st_=16,o=.6): return L(''.join(f'M0 {y} H200' for y in range(y0,y1,st_))+''.join(f'M{x} {y0} V{y1}' for x in range(st_//2,200,st_)),c,1,o)
def lingot(x,y,s=1,c='#F2C24A'): return at(x,y,s,P('M-15 0 L-11 -9 H11 L15 0Z',c),P('M-11 -9 L-8 -13 H14 L11 -9Z',lt(c,.45)),P('M11 -9 L14 -13 L18.500 -4 L15 0Z',dk(c,.3)),R(-7,-6.500,13,4,'none',.5,.6,f'stroke="{dk(c,.4)}" stroke-width=".9"'))
def rails(y,c='#C3CBDA',vx=100,w0=7,w1=62,b='#3A2414'):
    d=300-y;W=lambda t:w0+(w1-w0)*t;s=''
    for i in range(11):
        t=(i/11)**1.700;yy=y+d*t+2;w=W(t)*1.35;h=1.500+7*t;s+=P(f'M{vx-w:.1f} {yy:.1f} H{vx+w:.1f} L{vx+w*1.030:.1f} {yy+h:.1f} H{vx-w*1.030:.1f}Z',b)+L(f'M{vx-w:.1f} {yy:.1f} H{vx+w:.1f}',lt(b,.2),.8)
    for m in(-1,1): s+=poly([(vx+m*w0-.6,y),(vx+m*w0+.6,y),(vx+m*w1+3,300),(vx+m*w1-3,300)],c)+poly([(vx+m*w0,y),(vx+m*w0+.6,y),(vx+m*w1+3,300),(vx+m*w1+1,300)],dk(c,.45))
    return s
def plis(y,c,seed=23,n=9,o=1):
    r=random.Random(seed);s=''
    for i in range(n):
        x=200*(i+.5)/n+r.uniform(-8,8);w=r.uniform(8,16);a=r.uniform(-26,26)
        s+=P(f'M{x:.0f} {y+r.uniform(8,20):.0f} Q{x+a*.4-w*.3:.0f} {y+50} {x+a-w:.0f} 302 H{x+a+w:.0f} Q{x+a*.4+w*.5:.0f} {y+60} {x:.0f} {y+12}Z',lt(c,.13) if i%2 else dk(c,.28),o)
    return s
def algues(y,c,seed=24,n=12,h=46):
    r=random.Random(seed);s=''
    for i in range(n):
        x=200*(i+.5)/n+r.uniform(-9,9);a=h*r.uniform(.5,1.150);d=r.choice([-1,1])*r.uniform(3,7);k=lt(c,.1) if i%2 else dk(c,.2)
        s+=P(f'M{x-3:.0f} 302 Q{x-3+d:.0f} {y+(300-y)*.5:.0f} {x-2:.0f} {y+(300-y)*.2:.0f} T{x+d:.0f} {y-a*.6:.0f} Q{x+d*.2+3:.0f} {y:.0f} {x+3+d*.3:.0f} {y+(300-y)*.3:.0f} T{x+4:.0f} 302Z',k)
    return P(f'M-5 302 V{y+22} Q40 {y+8} 90 {y+20} T205 {y+14} V302Z',dk(c,.45))+s
def bulles(ps,c='#DDF8FF'): return ''.join(C(x,y,r,'none',.8,f'stroke="{c}" stroke-width="1"')+C(x-r*.3,y-r*.3,r*.25,c,.9) for x,y,r in ps)
def poissons(ps,c): return ''.join(at(x,y,s,P('M-9 0 Q-2 -5 6 0 L11 -4 V4 L6 0 Q-2 5 -9 0Z',c),C(-5,-.6,.8,'#fff'),mx=m) for x,y,s,m in ps)
def roseaux(y,c,seed=25,n=16,cotes=1):
    r=random.Random(seed);s=''
    for i in range(n):
        x=(r.uniform(-4,46) if i%2 else r.uniform(154,204)) if cotes else r.uniform(0,200);h=r.uniform(26,58);a=r.uniform(-8,8)
        s+=L(f'M{x:.0f} 302 Q{x:.0f} {y+h*.2:.0f} {x+a:.0f} {y-h*.5:.0f}',c if i%3 else lt(c,.12),2)+(R(round(x+a-2),round(y-h*.5-9),4,13,'#6A4224',2) if i%2 else P(f'M{x:.0f} {y+20:.0f} Q{x+a*1.500:.0f} {y-6:.0f} {x+a*3:.0f} {y-h*.2:.0f} Q{x+a*2:.0f} {y+6:.0f} {x+2:.0f} {y+30:.0f}Z',lt(c,.08)))
    return s
def sommets(y,c,neige_='#DCE6F4',seed=26,h=34,n=5,o=1):
    r=random.Random(seed);s='';x=-20
    for i in range(n):
        w=r.uniform(54,82);a=h*r.uniform(.6,1.150);m=x+w*r.uniform(.42,.58);s+=poly([(x,y),(m,y-a),(x+w,y)],c,o)+poly([(m,y-a),(x+w,y),(m+w*.1,y)],dk(c,.25),o)+poly([(m,y-a),(m-w*.14,y-a*.7),(m-w*.05,y-a*.74),(m,y-a*.62),(m+w*.06,y-a*.74),(m+w*.14,y-a*.7)],neige_,o*.9);x+=w*.62
    return s+R(0,y-1,200,302-y,c,o=o)
def marches(y,c,n=4,x0=0,x1=200):
    s='';yy=y;h=9
    for i in range(n): s+=R(x0,round(yy,1),x1-x0,round(h*.38,1),lt(c,.28-.05*i))+R(x0,round(yy+h*.38,1),x1-x0,round(h*.62+.6,1),dk(c,.12+.1*i));yy+=h;h*=1.35
    return s+R(x0,round(yy,1),x1-x0,round(302-yy,1),dk(c,.5))
def tetris(y,seed=27,o=1):
    g=['1100222003330044440','1155022033306644400','1557722888336664990','5577788822336699911'];pal={'1':'#3AB0C8','2':'#E9C23A','3':'#C84AA0','4':'#4A7AE0','5':'#5AC86A','6':'#E07A2E','7':'#C8302A','8':'#8A5AE0','9':'#3AB0C8'};s=''
    for j,l in enumerate(g):
        for i in range(12):
            q=l[(i+j)%len(l)]
            if q=='0': continue
            c=dk(pal[q],.2);x=i*17-2;yy=y+j*17;s+=R(x,yy,16.500,16.500,c)+P(f'M{x} {yy} h16.500 l-3 3 h-10.500 v10.500 l-3 3Z',lt(c,.35))+P(f'M{x+16.500} {yy} v16.500 h-16.500 l3 -3 h10.500 v-10.500Z',dk(c,.35))
    return s
def boutons(y,c='#3A4460',seed=28,n=3):
    r=random.Random(seed);s=''
    for j in range(n):
        for i in range(8):
            x=25+i*21.500;yy=y+j*19;k=r.randrange(5)
            s+=R(x-7,yy-6,14,12,dk(c,.35),2)+(C(x,yy,4,r.choice(['#5AF0A0','#FFD05A','#FF6A5A','#5AC0FF']),.85)+glow(x,yy,9,'#fff',.18) if k<2 else L(f'M{x} {yy+2} L{x+3} {yy-5}','#C3CBDA',2.400)+C(x,yy+2,2.600,'#8A98AE') if k==2 else R(x-5,yy-4,10,8,lt(c,.18),1.500))
    return s
def pilules(y,seed=29,n=13):
    r=random.Random(seed);s=''
    for i in range(n):
        x=r.uniform(8,192);yy=y+r.uniform(0,44);a=r.randrange(-60,60);k=1.050 if yy>y+20 else .8
        s+=at(round(x),round(yy),k,E(0,4,11,2.500,'#000',.35),R(-11,-4,22,8.500,'#F0F3F8',4.200),P('M0 -4 H-7 Q-11 -4 -11 0 Q-11 4.500 -7 4.500 H0Z','#C8242A'),L('M-7 -2 H7','#fff',1,.7),r=a)
    return s
def tubes(y,n=9,c='#C8202A',seed=30):
    r=random.Random(seed);s=R(8,y+26,184,7,'#3A4254',2)+R(8,y+56,184,9,'#2A3040',2)
    for i in range(n):
        x=20+i*20;h=r.uniform(14,34);s+=R(x-5,y,10,60,'#DCE8F2',4,.28)+R(x-4.300,y+58-h,8.600,h,c,3.600,.95)+R(x-6,y-5,12,8,['#8E1C2A','#2E5AA0','#E9C04A'][i%3],1.500)+L(f'M{x-2.500} {y+8} V{y+44}','#fff',1.200,.5)
    return s+R(8,y+26,184,2,'#8A98AE',1)
def fondu(y,c,o=.95): return fill(f'M0 {y} H200 V302 H0Z',(0,c,0),(.5,c,o),(1,c,1))
def balle(x,y,s=1,c='#D8E83A'): return E(x+1,y+6.500*s,8*s,2*s,'#000',.35)+C(x,y,7*s,c)+at(x,y,s,L('M-6 -3.500 Q0 0 -3.500 6 M3.500 -6 Q1 1 6.500 2.500','#fff',1.400),P('M2 -6.700 Q7 -4 7 0 Q7 5 1 7 Q6 0 2 -6.700Z',dk(c,.3),.6))
def fil(y,c='#0A0A10',n=2):
    s=''
    for j in range(n): s+=L(f'M-4 {y+j*16} Q100 {y+7+j*16} 204 {y+j*16}',c,1.600)+L(''.join(f'M{x-3} {y+j*16+(7*(1-((x-100)/104)**2)*.5):.0f} l6 -4 m-6 0 l6 4' for x in range(8,200,16)),c,1.400)
    return s
def poteaux(y,c,xs=(18,100,182),h=60): return ''.join(R(x-2.500,y,5,h,c)+R(x+1,y,1.500,h,lt(c,.25)) for x in xs)
def etoile(x,y,s,c='#E9B93F',o=1): return at(x,y,s,P('M0 -10 L2.900 -3.500 L10 -3 L4.500 1.700 L6.300 8.500 L0 4.700 L-6.300 8.500 L-4.500 1.700 L-10 -3 L-2.900 -3.500Z',c,o))
def fleurs(ps,c,s=1): return ''.join(at(x,y,s,L('M0 0 Q1 8 -1 18','#2E5A34',1.400),*[E(round(3.400*math.cos(a),1),round(3.400*math.sin(a),1),2.600,2.600,c) for a in [k*math.tau/5 for k in range(5)]],C(0,0,1.800,'#FFE08A')) for x,y in ps)
