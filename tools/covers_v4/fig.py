# Personnages OPSIS : corps articulé (hauteur 100, pieds en 0,0), vêtements coupés, visage, mains, lumière venant de la droite.
import math,random
from lib import P,L,E,C,R,G,at,op
def _h(c): c=c.lstrip('#');c=''.join(x*2 for x in c) if len(c)==3 else c;return [int(c[i:i+2],16) for i in(0,2,4)]
def mix(a,b,t): return '#%02X%02X%02X'%tuple(round(x+(y-x)*t) for x,y in zip(_h(a),_h(b)))
def lum(c): r,g,b=_h(c);return (.3*r+.59*g+.11*b)/255
SK=['#E3B08E','#D9A07C','#B97A55','#8A5636','#5E3823']
def samp(p,n=5):   # courbe passant près des articulations, coude et genou légèrement arrondis
    if len(p)==2: return [(p[0][0]+(p[1][0]-p[0][0])*t/n,p[0][1]+(p[1][1]-p[0][1])*t/n,t/n) for t in range(n+1)]
    o=[];m=len(p)-1
    for i in range(m):
        a,b=p[i],p[i+1];pr=p[i-1] if i else a;nx=p[i+2] if i+2<=m else b
        for t in range(n+(i==m-1)):
            u=t/n;k=.32
            m0=((b[0]-pr[0])*k,(b[1]-pr[1])*k) if i else ((b[0]-a[0])*.8,(b[1]-a[1])*.8)
            m1=((nx[0]-a[0])*k,(nx[1]-a[1])*k) if i+2<=m else ((b[0]-a[0])*.8,(b[1]-a[1])*.8)
            f=(2*u**3-3*u*u+1,u**3-2*u*u+u,-2*u**3+3*u*u,u**3-u*u)
            o.append((f[0]*a[0]+f[1]*m0[0]+f[2]*b[0]+f[3]*m1[0],f[0]*a[1]+f[1]*m0[1]+f[2]*b[1]+f[3]*m1[1],i+u))
    return o
def wat(ws,s,m):   # largeurs réparties le long du membre
    x=s/m*(len(ws)-1);i=min(int(x),len(ws)-2);u=x-i;u=u*u*(3-2*u);return ws[i]+(ws[i+1]-ws[i])*u
def nrm(q,i):
    a=q[max(0,i-1)];b=q[min(len(q)-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;return -dy/l,dx/l
def D(p): return 'M'+' '.join(f'{x:.1f} {y:.1f}' for x,y in p)+'Z'
def limb(p,ws,c,hi=None,cap=True,f0=.2):
    q=samp(p);m=len(p)-1;A=[];B=[];H1=[];H2=[]
    for i,(x,y,s) in enumerate(q):
        n=nrm(q,i);w=wat(ws,s,m);A.append((x+n[0]*w,y+n[1]*w));B.append((x-n[0]*w,y-n[1]*w))
        sg=1 if (n[0]*.9-n[1]*.45)>0 else -1;H1.append((x+n[0]*w*sg,y+n[1]*w*sg));H2.append((x+n[0]*w*sg*f0,y+n[1]*w*sg*f0))
    s=''
    if cap: s+=C(round(q[0][0],1),round(q[0][1],1),round(ws[0],1),c)
    s+=P(D(A+B[::-1]),c)
    if hi: s+=P(D(H1+H2[::-1]),hi)
    return s
def ang(a,b): return math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
def hand(w,a,c,hi,kind='rest',s=1):
    if kind=='fist': b=P('M-1 -2 Q2.6 -2.7 3.9 -1.3 Q4.6 .8 3.4 2.1 Q1 2.7 -1 1.9Z',c)+P('M.4 -2.2 Q3 -2.500 3.8 -1.2 L3.6 .2 Q2 -.6 .3 -.4Z',hi)
    elif kind=='open': b=P('M-1 -1.8 L2 -2.1 L5.6 -3.2 L6 -2.5 L3.8 -1.2 L7 -1 L7 -.2 L3.9 0 L6.6 .9 L6.3 1.6 L3.4 1.1 L5 2.4 L4.4 2.9 L1.8 1.9 L-1 1.7Z M.2 -1.7 L1.5 -4.6 L2.3 -4.3 L2.1 -1.8Z',c)
    elif kind=='point': b=P('M-1 -1.8 Q2.4 -2.3 3.4 -1.4 L7.2 -1.2 L7.2 -.3 L3.6 .1 Q3.8 1.8 2.400 2.2 L-1 1.7Z',c)
    else: b=P('M-1 -1.7 Q2 -2.1 3.6 -1.4 Q5.8 -.7 6.1 .5 Q5.6 1.7 3.4 1.7 Q1 1.9 -1 1.6Z M1 -1.6 Q2.6 -3 3.8 -2.2 L2.8 -1Z',c)
    return at(round(w[0],1),round(w[1],1),s,b,r=round(a,1))
def arm(sh,el,wr,c,hi,sk,skh,hk='rest',ws=(3.5,3.2,2.7,2.3),cuff=None,bare=0,fore=None):
    s=''
    a=ang(el,wr)
    if bare:   # manche courte ou bras nu
        s+=limb([sh,el,wr],(3.1,2.8,2.5,1.6),sk,skh)
        if bare<2: m=(sh[0]+(el[0]-sh[0])*.72,sh[1]+(el[1]-sh[1])*.72);s=s+hand(wr,a,sk,skh,hk)+limb([sh,m],(ws[0],ws[0]*1.02),c,hi);return s
        return s+hand(wr,a,sk,skh,hk)
    s+=hand(wr,a,sk,skh,hk)
    if cuff: d=math.radians(a);s+=limb([(wr[0]-1.6*math.cos(d),wr[1]-1.6*math.sin(d)),(wr[0]+.9*math.cos(d),wr[1]+.9*math.sin(d))],(1.9,1.9),cuff,cap=False)
    return s+limb([sh,el,wr],ws,c,hi)
def shoe(an,c,hi,d=1,view='f',r=0):
    if view=='f': b=P('M-2.4 -2 Q-3 1.500 -2.700 3 Q-1.500 4 .4 4 Q2.600 4 3 2.900 Q3 1 2.3 -2Z',c)+P('M.6 -1.8 L2.2 -1.8 Q3 1 2.9 2.7 L1 3Z',hi)
    else: b=P('M-2.700 -2.500 Q-3.300 2 -3 3.900 H7.400 Q7.900 2.300 5.600 1.300 Q3.200 .6 2.300 -2.200Z',c)+P('M-3 3.100 H7.500 V4 H-3Z',mix(c,'#000',.5))+P('M2.200 -1.800 Q3.200 .8 5.500 1.500 Q6.900 2 7.200 2.900 H3.500Z',hi)
    return at(round(an[0],1),round(an[1],1),1,b,mx=d,r=r)
# ---------- têtes
def face(o,big):
    sk,hi,sh=o['sk'],o['skh'],o['sks'];t=o.get('turn',.7)
    s=E(-5.2,-93,1.100,1.900,sh)+E(5.2,-93,1.100,1.900,sk)
    s+=P('M-5.200 -96.500 Q-5.400 -91.500 -4.200 -89.200 Q-2.300 -86.200 0 -86 Q2.300 -86.200 4.200 -89.200 Q5.400 -91.500 5.200 -96.500 Q5 -100.500 0 -100.500 Q-5 -100.500 -5.200 -96.500Z',sk)
    x=t
    s+=P(f'M-5.200 -96.500 Q-5.400 -91.500 -4.200 -89.200 Q-2.300 -86.200 0 -86 Q.6 -86.100 1 -86.200 Q-1.400 -87.500 -1.900 -89.800 L{x-1.3:.1f} -90.600 L{x-.5:.1f} -92 L{x-.7:.1f} -95.500 Q-2.600 -96.500 -3 -100Z',sh)
    if big:
        ec=o.get('eye','#1A1212');hr=o['hair'] if lum(o['hair'])<.55 else mix(o['hair'],'#3A2A1A',.55)
        s+=L(f'M{x-3.600:.1f} -95.300 Q{x-2.300:.1f} -96.200 {x-1.100:.1f} -95.400 M{x+1.100:.1f} -95.400 Q{x+2.300:.1f} -96.200 {x+3.500:.1f} -95.300',hr,.75)
        s+=L(f'M{x-3.300:.1f} -93.500 Q{x-2.300:.1f} -94.300 {x-1.300:.1f} -93.500 M{x+1.300:.1f} -93.500 Q{x+2.300:.1f} -94.300 {x+3.200:.1f} -93.500',ec,.6)+C(round(x-2.2,1),-93.3,.55,ec)+C(round(x+2.3,1),-93.3,.55,ec)
        s+=L(f'M{x+.5:.1f} -91.100 L{x-.7:.1f} -90.900',sh,.55)
        s+=L(f'M{x-1.600:.1f} -88.800 Q{x:.1f} {o.get("mouth",-88.5)} {x+1.700:.1f} -88.900',o.get('lip',mix(sh,'#5A1A1A',.45)),o.get('lw',.6))
    b=o.get('beard')
    if b=='full': s+=P('M-5.200 -93 Q-4 -90.500 -2.300 -90.400 Q0 -90.900 2.300 -90.400 Q4 -90.500 5.200 -93 Q5.300 -88 2.800 -85.500 Q0 -83.600 -2.800 -85.500 Q-5.300 -88 -5.200 -93Z M-1.700 -88.900 Q0 -88 1.700 -88.900 Q0 -89.500 -1.700 -88.900Z',o.get('bc',o['hair']),1,'fill-rule="evenodd"')
    if b=='long': s+=P('M-5.200 -93 Q-4 -90.500 -2.300 -90.400 Q0 -90.900 2.300 -90.400 Q4 -90.500 5.200 -93 Q5.800 -84 3 -79 Q.6 -76.500 -1 -78.500 Q-5.300 -84 -5.200 -93Z',o.get('bc',o['hair']))
    if b=='mou': s+=P(f'M{x-2.700:.1f} -89.300 Q{x-1.500:.1f} -90.700 {x:.1f} -90.200 Q{x+1.500:.1f} -90.700 {x+2.700:.1f} -89.300 Q{x:.1f} -89.500 {x-2.700:.1f} -89.300Z',o.get('bc',o['hair']))
    if o.get('glass'): s+=''.join(f'<circle cx="{x+a:.1f}" cy="-93.300" r="1.700" fill="{o.get("gf","none")}" stroke="{o["glass"]}" stroke-width=".5"/>' for a in(-2.3,2.3))+L(f'M{x-.6:.1f} -93.500 H{x+.6:.1f}',o['glass'],.5)
    return s
HAIR={
'short':('M-5.700 -93.800 Q-7 -99 -4.500 -101.300 Q-1.500 -103.300 2.200 -102.500 Q6.800 -101.400 5.700 -93.800 L4.900 -95 Q4.900 -97.500 3.600 -98.600 Q.5 -97.300 -3.600 -98.300 Q-4.900 -97 -4.900 -95Z','M1.500 -102.500 Q6.800 -101.600 5.700 -93.800 L4.900 -95 Q4.900 -97.500 3.600 -98.600 Q3.700 -100.800 1.500 -102.500Z'),
'side':('M-5.800 -92.800 Q-7.200 -98.800 -4.800 -101.200 Q-1 -104.300 3.400 -102.200 Q6.900 -100.300 5.800 -93.500 L5 -95.300 Q4.700 -97.600 3.200 -98.400 Q-1.200 -97.400 -3.200 -99.700 Q-4.700 -98 -4.900 -95Z','M-3 -99.800 Q-.6 -102.900 3.400 -102.200 Q6.900 -100.300 5.800 -93.500 L5 -95.300 Q4.700 -97.600 3.200 -98.400 Q-1.200 -97.400 -3 -99.800Z'),
'afro':('M-6.100 -92.500 Q-8 -95 -7 -98.500 Q-6 -103.500 0 -104 Q6 -103.500 7 -98.500 Q8 -95 6.100 -92.500 L5 -95.500 Q4.400 -98.500 0 -98.700 Q-4.400 -98.500 -5 -95.500Z','M2 -103.800 Q6.200 -103 7 -98.500 Q8 -95 6.100 -92.500 L5 -95.500 Q4.400 -98.500 3 -98.500Z'),
'crop':('M-5.500 -94.500 Q-6.200 -101.800 0 -102 Q6.200 -101.800 5.500 -94.500 Q4.900 -98.400 0 -98.800 Q-4.900 -98.400 -5.500 -94.500Z','M1.500 -101.800 Q6.200 -101.300 5.500 -94.500 Q4.900 -98 2.600 -98.600Z'),
'bald':('M-5.500 -92.800 Q-6.300 -95.300 -5.300 -97 L-4.800 -94Z M5.500 -92.800 Q6.300 -95.300 5.300 -97 L4.800 -94Z',''),
'long':('M-5.200 -94 Q-5.200 -97 -3.400 -99 Q0 -97.600 3.600 -99.200 Q5.200 -97 5.200 -94 L5.600 -90 Q8 -95 6.500 -99.500 Q4.500 -103.300 0 -103.200 Q-4.500 -103.300 -6.500 -99.500 Q-8 -95 -5.600 -90Z','M1 -103.200 Q4.800 -103.100 6.500 -99.500 Q8 -95 5.600 -90 L5.200 -94 Q5.200 -97 3.600 -99.200Z'),
'bun':('M-5.500 -93.500 Q-6.900 -99 -4.300 -101.300 Q-2.900 -102.600 -1.900 -102.800 Q-2.600 -106.400 .6 -106.600 Q3.700 -106.200 2.900 -102.700 Q6.900 -101 5.500 -93.500 Q4.900 -97.700 0 -98.700 Q-4.900 -97.700 -5.500 -93.500Z','M1.500 -102.800 Q6.900 -101 5.500 -93.500 Q4.900 -97 2.500 -98.200Z')}
BACKH={'long':'M-6.200 -98 Q-8.600 -88 -7.800 -76 Q-4 -73.500 -3 -78 H3 Q4 -73.500 7.800 -76 Q8.600 -88 6.200 -98Z','bob':'M-6 -98 Q-8 -92 -6.800 -86 Q-4 -84.500 -3.300 -87.500 H3.300 Q4 -84.500 6.800 -86 Q8 -92 6 -98Z'}
def head(o,big,view='f'):
    H=o['hair'];Hh=mix(H,o['rim'],.28 if lum(H)<.3 else .22);s=''
    hs=o.get('hs','short')
    if view=='f':
        if hs in BACKH: s+=P(BACKH[hs],mix(H,'#000',.25))
        s+=face(o,big);d=HAIR['long' if hs in BACKH else hs]
        if not o.get('hat') or hs in BACKH: s+=P(d[0],H)+(P(d[1],Hh) if d[1] else '')
        elif hs!='bald': s+=P('M-5.600 -92 L-5.700 -97 H-4.500 L-4.700 -93Z M5.600 -92 L5.700 -97 H4.500 L4.700 -93Z',H)
    elif view=='b':
        s+=E(-5.3,-93,1.1,1.9,o['sks'])+E(5.3,-93,1.100,1.900,o['skh'])+P('M-5.200 -97 Q-5.400 -91 -3.400 -87.600 H3.400 Q5.400 -91 5.200 -97Z',o['sk'])+P('M.8 -97 L5.200 -97 Q5.400 -91 3.400 -87.600 H1.200Z',o['skh'])
        if hs=='long': s+=P('M-6.300 -97 Q-6 -103.300 0 -103.300 Q6 -103.300 6.300 -97 Q8.600 -88 7.800 -76 Q4 -73 0 -74.500 Q-4 -73 -7.800 -76 Q-8.600 -88 -6.300 -97Z',H)+P('M1.500 -103 Q6 -102.500 6.300 -97 Q8.600 -88 7.800 -76 L4.200 -74.500 Q5.500 -90 1.500 -103Z',Hh)
        elif hs=='bob': s+=P('M-6.300 -97 Q-6 -103.300 0 -103.300 Q6 -103.300 6.300 -97 Q8 -91.500 6.900 -86.500 Q0 -84.300 -6.900 -86.500 Q-8 -91.500 -6.300 -97Z',H)+P('M1.500 -103 Q6 -102.500 6.300 -97 Q8 -91.500 6.900 -86.500 L3.800 -85.600 Q5 -94 1.500 -103Z',Hh)
        elif hs!='bald': k=1.100 if hs=='afro' else 1;s+=G(f'translate(0 {-95*(1-k):.1f}) scale({k})',P('M-5.700 -93.500 Q-7 -102.500 0 -102.700 Q7 -102.500 5.700 -93.500 Q5.200 -89.900 3.400 -89.300 Q0 -90.200 -3.400 -89.300 Q-5.200 -89.900 -5.700 -93.500Z',H),P('M1.600 -102.500 Q7 -102 5.700 -93.500 Q5.200 -89.900 3.400 -89.300 Q4.600 -96.500 1.600 -102.500Z',Hh))
    else:
        if hs in BACKH: s+=P('M-1 -101 Q-8 -101 -8 -92 Q-9.500 -84 -7 -76 Q-3.500 -75 -2.500 -80 L-.5 -90Z' if hs=='long' else 'M-1 -101 Q-8 -101 -7.500 -92 Q-7.500 -88 -6 -85.500 L-1 -87Z',H)
        s+=P('M-4 -86 Q-6.200 -92 -5.800 -96 Q-5 -101.700 .3 -101.700 Q4.500 -101.600 5 -97.600 L4.900 -95.700 L6.900 -92.600 Q6.900 -91.900 5.700 -91.900 L5.900 -90.900 L5.300 -90.400 L5.700 -89.600 L5.200 -88.700 Q5.400 -86.600 3 -86.500 L.5 -87.200 L0 -84Z',o['sk'])
        s+=P('M-4 -86 Q-6.200 -92 -5.800 -96 L1.500 -96 Q.2 -91 2.200 -88.500 Q1 -87.600 .5 -87.200 L0 -84Z',o['sks'])
        s+=L('M4.900 -97.500 L4.900 -95.700 L6.700 -92.700',o['skh'],.8)
        s+=P('M-1.300 -94.500 Q.4 -95.200 .5 -93.200 Q.3 -91.300 -1 -91.400Z',o['sk'])
        if big: s+=L('M3 -95.300 L4.800 -95.500',H if lum(H)<.5 else mix(H,'#321',.5),.7)+C(3.900,-93.800,.6,'#1A1212')+L('M4 -90.500 L5.600 -90.400',mix(o['sks'],'#5A1A1A',.4),.5)
        if hs=='bald': s+=P('M-5.800 -96 Q-6 -92 -4.500 -90 L-1.800 -92.500 L-2 -95.500Z',H)
        else:
            k=' Q-9 -103 -2 -104.500 Q5 -105 6 -99' if hs=='afro' else ' Q-8 -103 0 -103 Q5.400 -103 5.600 -98.200'
            s+=P(('M-4.600 -88.500 Q-7 -92 -6.600 -96'+k+' Q3.500 -99.200 1.800 -98.300 L1.500 -95 L.2 -94.500 L-1.500 -95.200 L-1.900 -91.500 Q-3.500 -90.800 -4.600 -88.500Z'),H)+P('M-.5 -103 Q5.400 -103 5.600 -98.200 Q3.500 -99.200 1.800 -98.300 Q1.500 -101.500 -.5 -103Z',Hh)
        if hs=='bun': s+=C(-7,-97.5,2.7,H)
        b=o.get('beard')
        if b in('full','long'): s+=P('M-.8 -93 Q1.500 -90.500 4 -91 L5.800 -90.800 L5.300 -90.200 L5.600 -89.300 Q6.500 '+('-86 3 -85' if b=='full' else '-80 3.500 -77')+' Q-.5 '+('-85.500' if b=='full' else '-83')+' -.8 -93Z',o.get('bc',H))
        if b=='mou': s+=P('M3.300 -90.300 Q4.500 -91.900 6 -91.300 L5.700 -90.500Z',o.get('bc',H))
        if o.get('glass'): s+=f'<circle cx="4.200" cy="-93.700" r="1.500" fill="none" stroke="{o["glass"]}" stroke-width=".5"/>'+L('M2.700 -94 L-1 -94.200',o['glass'],.5)
    return s
def hatd(k,c,b,rim,view='f'):
    h=mix(c,rim,.22);dk=mix(c,'#000',.35);s=''
    if k=='f':
        if view!='b': s+=P('M-5.300 -97 H5.300 L5.100 -93.800 Q0 -92.300 -5.100 -93.800Z','#0A0608',.5)
        s+=P('M-6.300 -97.500 Q-6.900 -103 -5 -107 Q-2.600 -108.700 0 -107 Q2.600 -108.700 5 -107 Q6.900 -103 6.300 -97.500Z',c)+P('M.6 -107 Q2.600 -108.700 5 -107 Q6.900 -103 6.300 -97.500 H2.500 Q3.600 -103 .6 -107Z',h)+P('M-6.500 -99.900 Q0 -98.200 6.500 -99.900 L6.400 -97 Q0 -95.300 -6.400 -97Z',b)
        s+=P('M-11.500 -98.200 Q-9 -96.500 -5.500 -97.500 Q0 -96.200 5.500 -97.500 Q9 -96.500 11.500 -98.200 Q10.500 -94.600 5.500 -94.300 Q0 -93.300 -5.500 -94.300 Q-10.500 -94.600 -11.500 -98.200Z',c)+L('M1 -95.900 Q7 -96 11 -97.700',h,.8)
    elif k=='c':
        s+=P('M-5.300 -96.500 H5.300 L5 -94.600 Q0 -93.300 -5 -94.600Z','#0A0608',.4)+P('M-7 -97 Q-9.300 -101.200 -5.500 -103.200 Q0 -105.300 5.500 -103.200 Q9.300 -101.200 7 -97 Q0 -99 -7 -97Z',c)+P('M1.500 -104.300 Q9.300 -103 7 -97 Q5 -97.700 3 -98 Q4.500 -101.500 1.500 -104.300Z',h)
        if view!='b': s+=P('M-6.300 -97.300 Q0 -99.300 6.300 -97.300 Q5.900 -95 0 -94.900 Q-5.900 -95 -6.300 -97.300Z',dk)
    elif k=='t':
        s+=P('M-5.300 -97 H5.300 L5.100 -94.300 Q0 -93 -5.100 -94.300Z','#0A0608',.45)+P('M-6.600 -114.500 Q0 -116 6.600 -114.500 Q5.600 -106 6.200 -97 H-6.200 Q-5.600 -106 -6.600 -114.500Z',c)+P('M2.600 -115.300 L6.600 -114.500 Q5.600 -106 6.200 -97 H3Z',h)+P('M-6.200 -100.500 Q0 -99.200 6.200 -100.500 V-97 Q0 -95.800 -6.200 -97Z',b)+P('M-10.500 -99 Q-8 -96.800 0 -96.600 Q8 -96.800 10.500 -99 Q9.500 -95.200 0 -94.800 Q-9.500 -95.200 -10.500 -99Z',c)
    elif k=='bonnet': s+=P('M-6 -96 Q-6.700 -103.800 0 -104 Q6.700 -103.800 6 -96 Q0 -98 -6 -96Z',c)+P('M1.500 -104 Q6.700 -103.500 6 -96 Q4.800 -96.600 3.200 -97Z',h)+P('M-6.400 -98.600 Q0 -100.800 6.400 -98.600 L6.200 -95.300 Q0 -97.300 -6.200 -95.300Z',b)
    elif k=='kepi':
        s+=P('M-5.300 -97 H5.300 L5 -94.600 Q0 -93.300 -5 -94.600Z','#0A0608',.45)+P('M-8.300 -103.500 Q0 -108.500 8.300 -103.500 Q8 -101 6 -100.500 V-97 Q0 -98.600 -6 -97 V-100.500 Q-8 -101 -8.300 -103.500Z',c)+P('M2 -106 Q6 -105.500 8.300 -103.500 Q8 -101 6 -100.500 V-97 L3.500 -97.600 Q4 -103 2 -106Z',h)+P('M-6 -101 Q0 -102.600 6 -101 V-98 Q0 -99.600 -6 -98Z',b)
        if view!='b': s+=P('M-5.800 -97.800 Q0 -99.300 5.800 -97.800 Q5.300 -94.900 0 -94.700 Q-5.300 -94.900 -5.800 -97.800Z','#07080B')+C(0,-101.8,1,'#E8C15A')
    elif k=='helm':
        s+=P('M-6.300 -95.500 Q-8 -104.700 0 -105 Q8 -104.700 6.300 -95.500 Q8.300 -94.900 8.300 -93.900 Q0 -96.500 -8.300 -93.900 Q-8.300 -94.900 -6.300 -95.500Z',c)+P('M1.500 -105 Q8 -104 6.300 -95.500 Q8.300 -94.900 8.300 -93.900 L4 -95Q5 -101 1.500 -105Z',h)
    elif k=='hood': s+=P('M-7.600 -84 Q-9 -96 -6 -101 Q-3 -105 0 -105 Q3 -105 6 -101 Q9 -96 7.600 -84 Q5.500 -82 4.700 -86.500 Q6.300 -94 4.300 -98 Q0 -101.500 -4.300 -98 Q-6.300 -94 -4.700 -86.500 Q-5.500 -82 -7.600 -84Z',c)+P('M1 -105 Q3.500 -104.800 6 -101 Q9 -96 7.600 -84 Q5.500 -82 4.700 -86.500 Q6.300 -94 4.300 -98 Q4 -102 1 -105Z',h)
    elif k=='cag': s+=P('M-5.700 -96 Q-5.800 -102.300 0 -102.500 Q5.800 -102.300 5.700 -96 Q5.700 -90 4 -87.500 L4.500 -81.500 H-4.500 L-4 -87.500 Q-5.700 -90 -5.700 -96Z M-4 -94.900 Q0 -96 4.600 -94.900 L4.200 -92 Q0 -91.200 -3.600 -92Z',c,1,'fill-rule="evenodd"')+P('M1.500 -102.400 Q5.800 -102 5.700 -96 Q5.700 -90 4 -87.500 L4.500 -81.500 H2.500 Q3 -86 2.800 -90 L4.200 -92 L4.600 -94.900 L2.800 -95.400 Q3 -100 1.500 -102.400Z',h)
    elif k=='cloche': s+=P('M-7 -92.500 Q-7.800 -104 0 -104.300 Q7.800 -104 7 -92.500 Q3 -96 -1 -96 Q-5 -95 -7 -92.500Z',c)+P('M2 -104 Q7.800 -103 7 -92.500 Q5.500 -94.500 4 -95 Q4.800 -100 2 -104Z',h)+P('M-7.200 -96.500 Q0 -100 7.200 -96.500 V-94.300 Q0 -98 -7.200 -94.300Z',b)
    return s
# ---------- postures (x>0 : côté lumière). épaules, coudes, poignets, genoux, chevilles
def pose(n,**k):
    B=dict(sl=(-8.800,-78),sr=(8.800,-78),el=(-12.600,-65),wl=(-12.300,-51.500),er=(12.800,-65),wr=(12.900,-51.500),hl=(-4,-49),hr=(4,-49),kl=(-5,-27),al=(-6.200,-4.500),kr=(5.300,-27.500),ar=(8,-4),hkl='rest',hkr='rest',dx=0)
    V=dict(
     stand={},
     pocket=dict(er=(15,-66),wr=(9.8,-54),hkr='none',kr=(6.300,-28),ar=(9.500,-4)),
     pockets=dict(el=(-14.700,-66),wl=(-9.600,-54),hkl='none',er=(14.900,-66),wr=(9.800,-54),hkr='none'),
     hip=dict(er=(19,-66),wr=(9.500,-56),hkr='fist',kr=(6.500,-28),ar=(10,-4)),
     hips=dict(el=(-19,-66),wl=(-9.500,-56),hkl='fist',er=(19,-66),wr=(9.500,-56),hkr='fist',kl=(-6.500,-27),al=(-9,-4),kr=(6.500,-27),ar=(9.500,-4)),
     up=dict(el=(-17,-92),wl=(-14.500,-108),er=(17.500,-91),wr=(16,-107.500),hkl='open',hkr='open'),
     fists=dict(el=(-17.500,-90),wl=(-13,-105),er=(17.500,-90),wr=(13.500,-105.500),hkl='fist',hkr='fist'),
     wave=dict(er=(18,-88),wr=(20,-103),hkr='open'),
     out=dict(el=(-21,-75.500),wl=(-32.500,-81),er=(21,-75.500),wr=(32.500,-81.500),hkl='open',hkr='open',kl=(-5.500,-27),kr=(6,-27.500)),
     point=dict(er=(21,-79),wr=(33,-81.500),hkr='point'),
     chin=dict(el=(-13.500,-65),wl=(4,-63),er=(11,-65),wr=(3.500,-81),hkr='fist',hkl='fist'),
     cross=dict(el=(-14,-66),wl=(5,-67),er=(14,-66),wr=(-5,-69),hkl='none',hkr='none'),
     hold=dict(er=(14,-65),wr=(21,-61),hkr='fist'),
     holdb=dict(el=(-13,-65),wl=(-3.500,-62),er=(13,-65),wr=(3.500,-62),hkl='fist',hkr='fist'),
     carry=dict(wl=(-14.500,-49),hkl='fist'),
     behind=dict(el=(-13.500,-66),wl=(-7,-57),er=(13.500,-66),wr=(7,-57),hkl='none',hkr='none'),
     photo=dict(el=(-13,-71),wl=(-4.500,-88),er=(13,-71),wr=(5,-88),hkl='fist',hkr='fist'),
     walkf=dict(kl=(-3.600,-28),al=(-3.200,-8),kr=(4.500,-26),ar=(5,-3.500),el=(-13.700,-66),wl=(-10.500,-53),er=(13.500,-65),wr=(15,-52)))
    B.update(V[n]);B.update(k);return B
def suitcol(c,rim): return mix(c,rim,.20 if lum(c)<.25 else .16)
def fig(x,y,h,look='suit',c='#1A1E28',po='stand',view='f',pants=None,shirt='#E9E6DC',tie=None,sk=1,hair='#1E1614',hs='short',hat=None,hc=None,hb='#3A2A20',rim='#FFE9C8',amb=None,side=1,r=0,shoes='#0C0B0E',prop=None,face_big=None,belt=None,trim=None,back='',mid=None,avant=None,**o):
    """personnage debout, de face ou de dos"""
    ps=po if isinstance(po,dict) else pose(po);skc=SK[sk] if isinstance(sk,int) else sk
    if amb: skc=mix(skc,amb,.28);shirt=mix(shirt,amb,.2)
    pants=pants or (mix(c,'#000',.18) if lum(c)>.12 else mix(c,'#000',.1))
    hi=suitcol(c,rim);phi=suitcol(pants,rim);dk=mix(c,'#000',.4);O=dict(sk=skc,skh=mix(skc,rim,.35),sks=mix(skc,'#2A1020',.42),hair=hair,hs=hs,hat=hat,rim=rim,**o)
    big=face_big if face_big is not None else h>=44
    s='';bk=view=='b'
    coat=look in('coat','parka','lab','cape');lady=look in('dress','gown','skirt')
    # jambes
    leg=(4.6,3.900,3.100,3) if look not in('bare','short') else (4.500,3.700,3.200,2.200)
    if look=='gown': pass
    else:
        bareleg=lady or look in('bare','short')
        for a,b,d,fd in((ps['hl'],ps['kl'],ps['al'],-1),(ps['hr'],ps['kr'],ps['ar'],1)):
            if bareleg:
                s+=limb([a,b,d],(4.300,3,2.900,1.600),O['sk'],O['skh'])
            else: s+=limb([a,b,d],leg,pants,phi)
            s+=shoe(d,shoes,mix(shoes,rim,.25),fd,'f')
    # bras derrière le corps
    ab=1 if look in('tee','short') else 2 if look in('bare','gown') or (look=='dress' and o.get('nosl')) else 0
    ws=(3.900,3.500,3.100,2.900) if coat else (3.500,3.200,2.700,2.400)
    cuff=shirt if look=='suit' and h>50 else None
    def ar(sd):
        sh,el,wr,hk=(ps['sl'],ps['el'],ps['wl'],ps['hkl']) if sd<0 else (ps['sr'],ps['er'],ps['wr'],ps['hkr'])
        if hk=='none':
            return limb([sh,el,wr],ws,c if not ab else O['sk'],hi if sd>0 else mix(c,rim,.08))
        return arm(sh,el,wr,c,hi if sd>0 else mix(c,rim,.09),O['sk'],O['skh'],hk,ws,cuff if hk!='open' or True else None,ab)
    front=[sd for sd in(-1,1) if (lambda w,e:abs(w[0])<9 and w[1]>-86)(ps['wl'] if sd<0 else ps['wr'],0) and ps['hkl' if sd<0 else 'hkr']!='none' or po=='cross']
    late=[-1,1] if (isinstance(po,str) and po=='photo' and not bk) else []
    if bk or late: front=[]
    if avant is not None: front=list(avant)
    for sd in(-1,1):
        if sd not in front and not late: s+=ar(sd)
    s+=limb([(0,-89),(0,-80)],(2.700,3.200),O['sks'],O['sk'],cap=False)
    # torse
    nk='M-3.200 -83.600 '
    if look=='suit' or look=='uni':
        T='M-3 -83.800 Q-9 -82.600 -11.900 -79.300 Q-12.800 -77 -11 -73 L-9.300 -61 Q-9.500 -52 -10.300 -44.500 Q-5 -43 -.6 -43.300 L0 -45 L.6 -43.300 Q5 -43 10.300 -44.500 Q9.500 -52 9.300 -61 L11 -73 Q12.800 -77 11.900 -79.300 Q9 -82.600 3 -83.800Z'
        s+=P(T,c)+P('M2 -83.800 L3 -83.800 Q9 -82.600 11.900 -79.300 Q12.800 -77 11 -73 L9.300 -61 Q9.500 -52 10.300 -44.500 Q8 -43.600 5.500 -43.400 Q6.300 -55 5 -62 Q7 -72 2 -83.800Z',hi)
        if bk: s+=L('M0 -80 V-45 M0 -56 V-43.500',dk,.7)
        elif look=='suit':
            s+=P('M-2.900 -84 L0 -64 L2.900 -84Z',shirt)+(P('M-1.200 -82.300 H1.200 L.8 -80.500 L1.500 -69 L0 -65 L-1.500 -69 L-.8 -80.500Z',tie) if tie else '')
            s+=P('M-3 -84.300 L-6.300 -78.500 L-4.300 -77 L-5 -75.600 L-.2 -63.500 L-2.200 -78Z',mix(c,rim,.13))+P('M3 -84.300 L6.300 -78.500 L4.300 -77 L5 -75.600 L.2 -63.500 L2.200 -78Z',mix(hi,rim,.15))+L('M0 -63.500 V-44',dk,.6)+C(.8,-60,.5,dk)+C(.8,-55,.5,dk)
            s+=L('M-7.700 -54.500 h3.700 M4.300 -54.500 h3.700',dk,.7)
        else: s+=P('M-3.300 -84.300 Q0 -82.300 3.300 -84.300 L3 -80.600 Q0 -79 -3 -80.600Z',trim or mix(c,rim,.35))+L('M0 -80 V-44',dk,.6)+''.join(C(1,yy,.65,trim or '#E8C15A') for yy in(-77,-71.500,-66,-55))+L('M-10.500 -80.500 L-7 -82 M7 -82 L10.500 -80.500',trim or '#E8C15A',1.400)
        if belt: s+=P('M-9.500 -61.500 Q0 -59.700 9.500 -61.500 L9.600 -58.400 Q0 -56.600 -9.600 -58.400Z',belt)
    elif coat:
        hem=-30 if look=='parka' else -20
        s+=P(f'M-3 -84 Q-9.500 -82.800 -12.600 -79.300 Q-13.600 -77 -11.700 -72 L-9.900 -60 Q-11.500 -42 -13.400 {hem} Q-7 {hem+2} -.6 {hem+1.5} L0 {hem-4} L.6 {hem+1.5} Q7 {hem+2} 13.400 {hem} Q11.500 -42 9.900 -60 L11.700 -72 Q13.600 -77 12.600 -79.300 Q9.500 -82.800 3 -84Z',c)
        s+=P(f'M2 -84 L3 -84 Q9.500 -82.800 12.600 -79.300 Q13.600 -77 11.700 -72 L9.900 -60 Q11.500 -42 13.400 {hem} Q10 {hem+1.6} 6.500 {hem+1.8} Q7.500 -42 5 -60 Q7 -72 2 -84Z',hi)
        if bk: s+=L(f'M0 -58 V{hem+1} M-5 -57 Q-6 -40 -7 {hem+1}',dk,.7)+P('M-5 -84.800 Q0 -82 5 -84.800 L6.500 -80.500 Q0 -77.500 -6.500 -80.500Z',mix(c,rim,.12))
        elif look=='parka': s+=L(f'M0 -82 V{hem+1}',o.get('zip',dk),.9)+L('M-9 -52 h5.500 M4 -52 h5.500 M-9.900 -61 Q0 -59.500 9.900 -61',dk,.8)+P('M-5 -85.500 Q0 -80.500 5 -85.500 L5.800 -81.500 Q0 -77.500 -5.800 -81.500Z',trim or mix(c,rim,.2))
        else:
            s+=P('M-2.700 -84 L0 -71 L2.700 -84Z',o.get('scarf',shirt))+P('M-3 -85 L-7.200 -79.500 L-5 -77.500 L-6 -75.500 L-.5 -66 L-1.500 -76Z',mix(c,rim,.14))+P('M3 -85 L7.200 -79.500 L5 -77.500 L6 -75.500 L.5 -66 L1.500 -76Z',mix(hi,rim,.16))
            s+=L(f'M.3 -66 V{hem+1}',dk,.7)+''.join(C(-2.500,yy,.6,dk)+C(3,yy,.6,dk) for yy in(-63,-55.500,-48))
            s+=L('M-9 -50 l4.500 .8 M5 -49.200 l4.500 -.8',dk,.9)
        b=belt if belt is not None else (mix(c,'#000',.45) if look=='coat' else None)
        if b: s+=P('M-10 -61.500 Q0 -59.700 10 -61.500 L10.100 -58.600 Q0 -56.800 -10.100 -58.600Z',b)+(R(-1.8,-60.4,3.6,3.4,mix(b,rim,.4),.5) if not bk else '')
    elif look in('tee','shirt','sweat','short'):
        s+=P('M-3.300 -83.600 Q-9 -82.400 -11.700 -79.300 Q-12.500 -77 -10.600 -72 L-9 -60 L-9.200 -46.500 Q0 -44.800 9.200 -46.500 L9 -60 L10.600 -72 Q12.500 -77 11.700 -79.300 Q9 -82.400 3.300 -83.600 Q0 -81.500 -3.300 -83.600Z',c)+P('M3.300 -83.600 Q9 -82.400 11.700 -79.300 Q12.500 -77 10.600 -72 L9 -60 L9.200 -46.500 Q7 -45.700 4.500 -45.500 Q6.300 -58 4 -66 Q6 -75 3.300 -83.600Z',hi)
        if look=='shirt' and not bk: s+=L('M0 -81.500 V-46',dk,.5)+P('M-3.500 -84.300 L0 -81 L3.500 -84.300 L4.300 -81 L1.500 -79.300 L0 -81 L-1.500 -79.300 L-4.300 -81Z',mix(c,'#fff',.3))+L('M-6 -47 V-80 M6 -47 V-80' if o.get('braces') else 'M0 0',o.get('braces','#000'),1.100)
        s+=L('M-8.500 -60 Q-6 -56 -7.500 -51 M7 -52 Q4.500 -50 2 -50.500',dk,.5,.7)
        if look=='short': s+=P('M-9.300 -52 H9.300 L10 -34 Q5.500 -32.500 1 -34 L0 -43 L-1 -34 Q-5.500 -32.500 -10 -34Z',pants)+P('M4 -52 H9.300 L10 -34 Q8 -33.200 5.500 -33.200Z',phi)
    elif look=='bare':
        s+=P('M-3.200 -83.600 Q-9 -82.600 -12 -79.500 Q-13 -76 -10.800 -71 L-8.300 -59 L-8.900 -48 H8.900 L8.300 -59 L10.800 -71 Q13 -76 12 -79.500 Q9 -82.600 3.200 -83.600Z',O['sk'])+P('M3.200 -83.600 Q9 -82.600 12 -79.500 Q13 -76 10.800 -71 L8.300 -59 L8.900 -48 H5 Q6 -58 4 -64 Q8 -72 3.200 -83.600Z',O['skh'])+(L('M-8.500 -72.500 Q-4 -69.500 -.4 -72 Q4 -69.500 8.500 -72.500 M0 -71 V-54 M-4 -64 h2.500 M1.500 -64 h2.500 M-4 -59.500 h2.500 M1.500 -59.500 h2.500' if not bk else 'M0 -80 V-52 M-7 -76 Q-4 -71 -5 -67 M7 -76 Q4 -71 5 -67',O['sks'],.7))+P('M-9.200 -54 H9.200 L10.200 -33 Q5.500 -31.500 .8 -33 L0 -43 L-.8 -33 Q-5.500 -31.500 -10.200 -33Z',pants)+P('M4 -54 H9.200 L10.200 -33 Q8 -32 5.500 -32.200Z',phi)+(R(-9.3,-54.5,18.6,3.4,belt,.5) if belt else '')
    elif lady:
        hem={'gown':0,'dress':-24,'skirt':-22}[look];f={'gown':15,'dress':11,'skirt':9.500}[look]
        s+=P(f'M-3.200 -83 Q-7.500 -82 -9.900 -79 Q-10.600 -77 -9 -72 Q-6 -65 -6.200 -61 Q-9.500 -53 -{f} {hem} Q0 {hem+2.4} {f} {hem} Q9.500 -53 6.200 -61 Q6 -65 9 -72 Q10.600 -77 9.900 -79 Q7.500 -82 3.200 -83 Q0 -79 -3.200 -83Z',c)
        s+=P(f'M3.200 -83 Q7.500 -82 9.900 -79 Q10.600 -77 9 -72 Q6 -65 6.200 -61 Q9.500 -53 {f} {hem} Q{f*.7:.1f} {hem+1.3} {f*.45:.1f} {hem+1.6} Q5 -52 2.500 -61 Q5 -72 3.200 -83Z',hi)
        s+=L(f'M-3 -58 Q-5 -45 -{f*.5:.1f} {hem+1} M1 -57 Q1.500 -42 {f*.12:.1f} {hem+1}',dk,.7,.8)
        s+=P('M-6.300 -62.500 Q0 -60.800 6.300 -62.500 L6.400 -59.800 Q0 -58 -6.400 -59.800Z',belt or mix(c,'#000',.35))
        if trim and not bk: s+=P('M-3.600 -84 L0 -76.500 L3.600 -84 L5.500 -81.500 L.8 -73 H-.8 L-5.500 -81.500Z',trim)
    elif look=='robe':
        s+=P('M-3 -84 Q-10 -82.500 -13 -78 Q-14.500 -60 -15.500 -2 Q0 2 15.500 -2 Q14.500 -60 13 -78 Q10 -82.500 3 -84Z',c)+P('M3 -84 Q10 -82.500 13 -78 Q14.500 -60 15.500 -2 Q12 -.8 7 -.2 Q8 -60 3 -84Z',hi)+L('M-4 -60 Q-6 -30 -7 -1 M1 -58 Q2 -30 1 0',dk,.8)+(P('M-8 -60.500 Q0 -58.500 8 -60.500 L8 -58 Q0 -56 -8 -58Z',belt) if belt else '')
    s+=mid or ''
    for sd in front: s+=ar(sd)
    d=o.get('tilt',0);hd=head(O,big,view)+(hatd(hat,hc or c,hb,rim,view) if hat else '')+casq(o,view)+(o.get('xt') or '')
    s+=G(f'rotate({d} 0 -86)',hd) if d else hd
    for sd in late: s+=ar(sd)
    return at(x,y,h/100,back,s,prop or '',mx=side,r=r)

# ---------- profil (vers la droite). angles en degrés : 0 = vers le bas, + = vers l'avant
def fk(o,a,l): return (o[0]+l*math.sin(math.radians(a)),o[1]+l*math.cos(math.radians(a)))
PP=dict(
 stand=dict(lean=2,arms=((4,14),(-4,8)),legs=((2,0),(-3,-5))),
 walk=dict(lean=5,arms=((-24,-8),(24,44)),legs=((23,8),(-14,-34))),
 trudge=dict(lean=20,arms=((8,40),(-6,30)),legs=((30,4),(-10,-38)),neck=8),
 run=dict(lean=14,arms=((-52,38),(38,122)),legs=((62,-8),(-22,-86))),
 sprint=dict(lean=20,arms=((52,128),(-66,20)),legs=((72,-4),(-34,-78))),
 sitg=dict(lean=16,arms=((44,86),(38,80)),legs=((142,20),(136,14)),neck=14,sit=1),   # assis par terre, genoux relevés
 chair=dict(lean=4,arms=((26,70),(20,64)),legs=((84,2),(80,-6)),sit=1),
 write=dict(lean=14,arms=((34,86),(26,80)),legs=((84,-4),(80,-12)),sit=1,neck=10),
 kneel=dict(lean=10,arms=((30,70),(24,60)),legs=((84,0),(4,-88)),sit=0),
 climb=dict(lean=16,arms=((130,160),(60,110)),legs=((78,4),(-6,-24)),neck=-22),
 dig=dict(lean=34,arms=((26,50),(44,62)),legs=((34,4),(-18,-24)),neck=8),
 aim=dict(lean=8,arms=((62,96),(84,92)),legs=((26,8),(-16,-22))),
 point=dict(lean=2,arms=((84,90),(-4,12)),legs=((8,0),(-8,-12))),
 row=dict(lean=-8,arms=((58,88),(52,84)),legs=((84,20),(80,16)),sit=1),
 pull=dict(lean=26,arms=((-34,-20),(-26,-12)),legs=((36,6),(-22,-46)),neck=4),
 hang=dict(lean=-6,arms=((170,178),(150,176)),legs=((24,-20),(-2,-34)),neck=-20),
 think=dict(lean=20,arms=((40,140),(30,74)),legs=((88,-6),(82,-14)),sit=1,neck=16))
def pfig(x,y,h,look='suit',c='#1A1E28',po='stand',pants=None,shirt='#E9E6DC',sk=1,hair='#1E1614',hs='short',hat=None,hc=None,hb='#3A2A20',rim='#FFE9C8',amb=None,side=1,r=0,shoes='#0C0B0E',prop=None,propb=None,hk=('rest','rest'),belt=None,pack=None,big=None,neck=None,**o):
    """personnage de profil ; y = sol (pieds ou assise). propb : objet derrière le bras proche. renvoie at(...)"""
    p=dict(PP[po]) if isinstance(po,str) else dict(po);skc=SK[sk] if isinstance(sk,int) else sk
    if amb: skc=mix(skc,amb,.28);shirt=mix(shirt,amb,.2)
    pants=pants or mix(c,'#000',.18);hi=suitcol(c,rim);dk=mix(c,'#000',.4);pf=mix(pants,'#000',.35);phi=suitcol(pants,rim);cf=mix(c,'#000',.32)
    O=dict(sk=skc,skh=mix(skc,rim,.35),sks=mix(skc,'#2A1020',.42),hair=hair,hs=hs,hat=hat,rim=rim,**o)
    big=big if big is not None else h>=44
    H=(0,-47);coat=look in('coat','parka','lab');bare=look in('bare','short');lady=look in('dress','gown')
    def leg(a): k=fk(H,a[0],21.500);return [H,k,fk(k,a[1],21)]
    ln,lf=leg(p['legs'][0]),leg(p['legs'][1])
    if p.get('sit'): dy=-(H[1]+5.500)
    else: dy=-max(ln[2][1],lf[2][1])-3.900
    N=fk(H,180-p['lean'],36);S=fk(H,180-p['lean'],31.500);S=(S[0]+.5,S[1])
    s=''
    W=(6.200,4.500,3.500,2.600) if not bare else (5.600,4,3.300,2.100)
    def foot(l,c2):
        a=ang(l[1],l[2])-90
        return shoe(l[2],c2,mix(c2,rim,.25),1,'s',r=max(-60,min(35,a*.75 if not p.get('flat') else 0)))
    def arm_(a,far):
        e=fk(S,a[0],15.500);w=fk(e,a[1],14);k=hk[1 if far else 0]
        cc,hh=(cf,mix(cf,rim,.1)) if far else (mix(c,rim,.05),hi)
        sk_,skh_=(mix(O['sk'],'#2A1020',.25),O['sk']) if far else (O['sk'],O['skh'])
        ab=2 if look in('bare','gown') else 1 if look in('tee','short') else 0
        return arm(S,e,w,cc,hh,sk_,skh_,k,(4.300,3.600,3,2.700) if coat else (4,3.300,2.700,2.300),shirt if look=='suit' and h>50 else None,ab),w
    af,wf=arm_(p['arms'][1],1);an,wn=arm_(p['arms'][0],0)
    if pack: b=fk(H,180-p['lean'],20);s+=G(f'translate({b[0]:.1f} {b[1]:.1f}) rotate({p["lean"]})',P('M-6 -14 Q-17 -15 -17 -3 V9 Q-16 13 -6 12Z',pack),P('M-6 -14 Q-14 -15 -16.500 -8 L-6 -7Z',mix(pack,rim,.25)))
    s+=af
    def jambe(l,near):
        if bare:
            q=limb(l,W,O['sk'] if near else mix(O['sk'],'#2A1020',.3),O['skh'] if near else O['sk'])+foot(l,shoes if near else mix(shoes,'#000',.3))
            u=.72 if p.get('sit') else .65;m=(l[0][0]*(1-u)+l[1][0]*u,l[0][1]*(1-u)+l[1][1]*u)
            return q+limb([l[0],m],(6.600,6.200),pants if near else pf,phi if near else None)
        if lady and not p.get('sit'): return limb(l,(4.500,3.200,2.800,1.600),O['sk'],O['skh'])+foot(l,shoes)
        if near: return limb(l,W,pants,phi)+foot(l,shoes)
        return limb(l,W,pf,mix(pf,rim,.1))+foot(l,mix(shoes,'#000',.3))
    s+=jambe(lf,0)
    if not p.get('sit'): s+=jambe(ln,1)
    # cou, torse
    nd=p['lean']*.5+(p.get('neck',0) if neck is None else neck)
    s+=limb([S,(N[0]+.8,N[1]-1.500)],(3.400,3),O['sks'],O['sk'],cap=False)
    m=fk(H,180-p['lean'],14);mm=fk(H,180-p['lean'],24);tc,th=(O['sk'],O['skh']) if look=='bare' else (c,hi)
    lo=(H[0]-(.4),H[1]+(1.500 if look in('tee','bare','short','shirt') else 4))
    tq=[lo,m,mm,(S[0]-.3,S[1]-1.200)]
    s+=limb(tq,(6.900,6,6.700,7.500,5.200),tc,th,cap=False,f0=.45)
    s+=P(f'M{S[0]-6:.1f} {S[1]:.1f} Q{N[0]-5.500:.1f} {N[1]-.5:.1f} {N[0]-2.200:.1f} {N[1]-1:.1f} L{N[0]+3:.1f} {N[1]+.6:.1f} Q{S[0]+5.500:.1f} {S[1]-1.500:.1f} {S[0]+6.500:.1f} {S[1]+3:.1f}Z',tc)
    if coat or lady or look=='robe':
        L1={'coat':27,'parka':14,'lab':24,'dress':25,'gown':46,'robe':44}[look]
        if p.get('sit'): s+=jambe(ln,1)+limb([H,(H[0]*.12+ln[1][0]*.88,H[1]*.12+ln[1][1]*.88)],(7.300,6.300),c,hi)
        else:
            a1=max(p['legs'][0][0],p['legs'][1][0])*.62;a2=min(p['legs'][0][0],p['legs'][1][0])*.75
            f1=fk((6.300,-49),a1+3,L1);b1=fk((-6.500,-49),a2-5,L1)
            s+=P(f'M6.200 -58 Q7.500 -48 {f1[0]:.1f} {f1[1]:.1f} Q{(f1[0]+b1[0])/2:.1f} {max(f1[1],b1[1])+1.500:.1f} {b1[0]:.1f} {b1[1]:.1f} Q-8.500 -48 -6 -58Z',c)
            s+=P(f'M6.200 -58 Q7.500 -48 {f1[0]:.1f} {f1[1]:.1f} L{f1[0]*.55+b1[0]*.45:.1f} {(f1[1]+b1[1])/2+1:.1f} Q3 -48 3 -58Z',hi)
            s+=L(f'M-1 -52 L{f1[0]*.25+b1[0]*.75:.1f} {b1[1]:.1f}',dk,.7,.8)
    if look=='suit' and not p.get('sit'): s+=P('M6 -56 L8.300 -41 Q1 -38.500 -7.500 -41.500 L-6 -56Z',c)+P('M6 -56 L8.300 -41 Q6 -40 3.500 -39.800 L3 -56Z',hi)
    if belt: w1=fk(H,180-p['lean'],11);s+=at(round(w1[0],1),round(w1[1],1),1,P('M-6.200 -1.400 Q0 .6 6.400 -1.400 V1.600 Q0 3.400 -6.300 1.600Z',belt),r=p['lean'])
    if look=='suit': s+=P(f'M{N[0]+1.500:.1f} {N[1]-.8:.1f} L{N[0]+3.600:.1f} {N[1]+.4:.1f} L{mm[0]+7.300:.1f} {mm[1]:.1f} L{mm[0]+5:.1f} {mm[1]-2:.1f}Z',shirt)
    if look in('coat','parka','uni','lab'): s+=P(f'M{N[0]-4.500:.1f} {N[1]-2.500:.1f} L{N[0]+3.800:.1f} {N[1]-1:.1f} L{N[0]+4.500:.1f} {N[1]+2.600:.1f} L{N[0]-5:.1f} {N[1]+2:.1f}Z',o.get('trim') or mix(c,rim,.2))
    s+=G(f'translate({N[0]:.1f} {N[1]+1.200:.1f}) rotate({nd:.1f}) translate(0 84)',head(O,big,'s'),pro_hat(hat,hc or c,hb,rim) if hat else '',casq(o,'s'),o.get('xt') or '')
    pr=lambda q,w:(q(w) if callable(q) else q) or ''
    if p.get('sit') and not (coat or lady): s+=jambe(ln,1)
    s+=pr(propb,(wn,wf))+an+pr(prop,(wn,wf))
    return at(x,y,h/100,G(f'translate(0 {dy:.1f})',s),mx=side,r=r)
def pro_hat(k,c,b,rim):
    h=mix(c,rim,.22);dk=mix(c,'#000',.35)
    if k=='f': return P('M-6.700 -98 Q-7.500 -104 -5.500 -107 Q-2 -109 1.500 -106.500 Q4.500 -107.500 5.500 -104.500 L6.200 -98Z',c)+P('M1.500 -106.500 Q4.500 -107.500 5.500 -104.500 L6.200 -98 H2.500Z',h)+P('M-6.900 -100.600 Q0 -99 6 -100.800 L6.300 -97.400 Q0 -96 -6.800 -97.400Z',b)+P('M-12 -98 Q-9 -99.500 -6 -97.800 Q0 -96.600 6 -98 Q10 -97.800 12.500 -95 Q6 -94 0 -94.700 Q-8 -95 -12 -98Z',c)
    if k=='c': return P('M-6.700 -96 Q-9 -102 -4 -103.500 Q3 -105 6.500 -100 Q7 -98 6.300 -97 Q0 -97.500 -6.700 -96Z',c)+P('M0 -104 Q4.500 -103.500 6.500 -100 Q7 -98 6.300 -97 L2.500 -97.200Z',h)+P('M2 -98.300 Q6.500 -99 10 -95.500 Q6 -95.700 2.500 -95.900Z',dk)
    if k=='t': return P('M-6.800 -115 Q0 -116.500 6.300 -114.500 Q5.500 -106 6.200 -97.500 H-6.400 Q-5.600 -106 -6.800 -115Z',c)+P('M2.500 -115.500 L6.300 -114.500 Q5.500 -106 6.200 -97.500 H3Z',h)+P('M-6.300 -101 H6 V-97.500 H-6.400Z',b)+P('M-11 -99.500 Q-7 -97 0 -97 Q7 -97 11 -99 Q8 -95 0 -95.200 Q-8 -95 -11 -99.500Z',c)
    if k=='bonnet': return P('M-6.700 -94.500 Q-8 -103.500 0 -104 Q6.500 -103.500 5.800 -97.500 Q0 -98 -6.700 -94.500Z',c)+P('M-7 -96.500 Q0 -101 6.200 -99.500 L6 -96.700 Q0 -97.500 -6.700 -93Z',b)
    if k=='kepi': return P('M-7.500 -102.500 Q0 -108 7.500 -104.500 Q8 -102 5.800 -101 V-97.500 H-6.500 V-100Z',c)+P('M-6.500 -100.800 L5.900 -101.600 V-98.300 L-6.500 -97.500Z',b)+P('M3.500 -98.200 Q8 -98.500 9.800 -95 L4 -95.800Z','#07080B')
    if k=='helm': return P('M-7 -94.500 Q-8.500 -104.700 -.5 -105 Q6.500 -104.700 6.300 -97 L9 -95.200 Q0 -95.500 -9 -92.300Z',c)+P('M1 -105 Q6.500 -104 6.300 -97 L9 -95.200 L3.500 -95.300Z',h)
    if k=='hood': return P('M-6.500 -82.500 Q-9.500 -95 -5.500 -101 Q-1 -106 4 -103 Q6 -101.500 6 -98.500 Q1 -100 .5 -94 Q.8 -88 2.500 -84Z',c)+P('M0 -104.200 Q3 -103.700 4 -103 Q6 -101.500 6 -98.500 Q1 -100 .5 -94 Q-1.500 -100 0 -104.200Z',h)
    if k=='cag': return P('M-6.200 -95 Q-6 -102.700 .3 -102.700 Q5 -102.500 5.500 -98 L5.300 -95.900 L1 -95.500 L1 -92.300 L7 -92 L6 -87 L4 -85.500 L1 -81.500 H-5 L-4.500 -87 Q-6.300 -91 -6.200 -95Z',c)+P('M.5 -102.700 Q5 -102.500 5.500 -98 L5.300 -95.900 L3 -95.700 Q3 -100 .5 -102.700Z',h)
    if k=='cloche': return P('M-7.500 -91.500 Q-9 -103.500 -.5 -104 Q6.500 -103.500 6.500 -97 Q7 -95.700 6 -95.500 Q0 -96.500 -7.500 -91.500Z',c)+P('M-8 -95 Q0 -100.500 6.400 -99 L6.500 -96.700 Q0 -98 -7.800 -92.700Z',b)
    return ''

def casq(o,view):
    c=o.get('ph')
    if not c: return ''
    if view=='s': return L('M-1.500 -92 Q-4.500 -106 1.500 -105.500',c,1.500)+E(-.8,-92.500,2.700,3.600,c)+E(-.4,-92.500,1.500,2.200,mix(c,'#fff',.35))
    return L('M-6.300 -93 Q-7.200 -106 0 -106 Q7.200 -106 6.300 -93',c,1.700)+R(-8.200,-96.500,3.200,7,c,1.400)+R(5,-96.500,3.200,7,mix(c,'#fff',.2),1.400)
def hd(x,y,s,view='f',sk=1,hair='#1E1614',hs='short',hat=None,hc='#333',hb='#222',rim='#FFE9C8',amb=None,cou=1,r=0,mx=1,**o):
    """tête seule, base du cou en (x,y)"""
    k=SK[sk] if isinstance(sk,int) else sk
    if amb: k=mix(k,amb,.28)
    O=dict(sk=k,skh=mix(k,rim,.35),sks=mix(k,'#2A1020',.42),hair=hair,hs=hs,hat=hat,rim=rim,**o)
    b=(limb([(0,-90),(0,-80)],(2.700,3.200),O['sks'],O['sk'],cap=False) if cou and view!='s' else '')+head(O,True,view)
    if hat: b+=pro_hat(hat,hc,hb,rim) if view=='s' else hatd(hat,hc,hb,rim,view)
    return at(x,y,s,G('translate(0 82)',b+casq(o,view)+(o.get('xt') or '')),r=r,mx=mx)
