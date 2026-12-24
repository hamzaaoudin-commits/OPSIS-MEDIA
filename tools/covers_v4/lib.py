import math,random,json,re
_n=[0]
def nid(p='gA'): _n[0]+=1;return p+str(_n[0])
def st(*s): return ''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a}"' if a<1 else '')+'/>' for o,c,a in [(tuple(x)+(1,))[:3] for x in s])
def op(o): return '' if o==1 else f' opacity="{o}"'
def cover(c0,c1,*b):
    return f'<svg viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="gA0" x1="0" y1="0" x2="0" y2="1">{st((0,c0),(1,c1))}</linearGradient></defs><rect width="200" height="300" fill="url(#gA0)"/>'+''.join(b)+'</svg>'
class LG:   # dégradé : renvoie url et ajoute sa définition à la première utilisation
    pass
def lin(*s,v=(0,0,0,1),user=False):
    i=nid();u=' gradientUnits="userSpaceOnUse"' if user else ''
    return f'<linearGradient id="{i}" x1="{v[0]}" y1="{v[1]}" x2="{v[2]}" y2="{v[3]}"{u}>{st(*s)}</linearGradient>',f'url(#{i})'
def rad(*s,c=(.5,.5,.5)):
    i=nid();return f'<radialGradient id="{i}" cx="{c[0]}" cy="{c[1]}" r="{c[2]}">{st(*s)}</radialGradient>',f'url(#{i})'
def P(d,f,o=1,x=''): return f'<path d="{d}" fill="{f}"{op(o)} {x}/>'.replace(' />','/>')
def L(d,c,w=1,o=1,x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{op(o)} {x}/>'.replace(' />','/>')
def R(x,y,w,h,f,r=0,o=1,e=''): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{f}"'+(f' rx="{r:g}"' if r else '')+op(o)+(' '+e if e else '')+'/>'
def C(x,y,r,f,o=1,e=''): return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}"{op(o)}'+(' '+e if e else '')+'/>'
def E(x,y,a,b,f,o=1,e=''): return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{a:g}" ry="{b:g}" fill="{f}"{op(o)}'+(' '+e if e else '')+'/>'
def G(t,*b,o=1): return f'<g transform="{t}"{op(o)}>'+''.join(b)+'</g>'
def at(x,y,s,*b,r=0,mx=1): return G(f'translate({x:g} {y:g})'+(f' rotate({r:g})' if r else '')+f' scale({s*mx:g} {s:g})',*b)
def poly(p,f,o=1): return P('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+'Z',f,o)
def glow(x,y,r,c,a=.8,ry=None,mid=None):
    d,u=rad((0,c,a),(mid or .4,c,a*.4),(1,c,0));return d+E(x,y,r,ry or r,u)
def fill(d,*s,v=(0,0,0,1),o=1):
    a,u=lin(*s,v=v);return a+P(d,u,o)
def clip(d,*b):
    i=nid('gB');return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">'+''.join(b)+'</g>'
def stars(n,y1=150,seed=1,c='#fff',x0=0,x1=200,y0=28):
    r=random.Random(seed);return '<g fill="'+c+'">'+''.join(f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.choice([.5,.6,.8,1.1])}" opacity="{r.choice([.5,.7,.9])}"/>' for _ in range(n))+'</g>'
def moon(x,y,r,c='#F3EBD6',g='#F3EBD6',a=.35): return glow(x,y,r*2.6,g,a)+C(x,y,r,c)+C(x-r*.3,y-r*.2,r*.18,'#000',.07)+C(x+r*.35,y+r*.3,r*.25,'#000',.07)+C(x+r*.1,y-r*.5,r*.12,'#000',.06)
def snow(n,seed=2,c='#fff',y0=30,y1=230,o=.8): 
    r=random.Random(seed);return f'<g fill="{c}" opacity="{o}">'+''.join(f'<circle cx="{r.uniform(0,200):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(.6,2):.1f}"/>' for _ in range(n))+'</g>'
def rain(n,seed=3,c='#fff',dx=-5,l=14,o=.3,y0=10,y1=230):
    r=random.Random(seed);d=''.join(f'M{(x:=r.uniform(0,205)):.0f} {(y:=r.uniform(y0,y1)):.0f} l{dx} {l}' for _ in range(n));return L(d,c,.9,o)
def ridge(pts,f,o=1): return P('M'+' L'.join(f'{x} {y}' for x,y in pts)+' L200 300 L0 300Z',f,o)
def peak(x,y,w,h,a,b,seed=1,snowc=None):   # montagne à deux faces : lumière à gauche, ombre à droite
    r=random.Random(seed);k=[(x,y)];n=5
    for i in range(1,n+1): k.append((x+w*.10*math.sin(i*2.1+seed)+w*.03*i,y+h*i/n))
    s=poly([(x,y),(x-w*.5*.35,y+h*.38),(x-w*.5*.62,y+h*.6),(x-w*.5,y+h)]+k[::-1],a)
    s+=poly([(x,y),(x+w*.5*.3,y+h*.3),(x+w*.5*.55,y+h*.62),(x+w*.5,y+h)]+k[::-1],b)
    return s
def waves(y,c,n=3,o=.5,w=1.2,step=12,amp=3): 
    return ''.join(L(f'M-10 {y+i*step} '+' '.join(f'q{12.5} {-amp if k%2 else amp} 25 0' for k in range(9)),c,w,o*(1-.2*i)) for i in range(n))
def sheet(x,y,w,h,r=0,c='#F4ECD8',lc='#9A8E76',n=4,o=1): return at(x,y,1,R(-w/2,-h/2,w,h,c,.8)+L(''.join(f'M{-w*.36:.1f} {-h*.32+i*h*.17:.1f} h{w*(.7 if i%3 else .5):.1f}' for i in range(n)),lc,max(.7,h*.035)),r=r)
# ---- personnages : pieds en (0,0), hauteur 100
def hatF(c,b): return P('M-13 -93 Q-8 -90 0 -90 Q8 -90 13 -93 Q11 -97 7 -97.500 L6 -104 Q5 -107 0 -106 Q-5 -107 -6 -104 L-7 -97.500 Q-11 -97 -13 -93Z',c)+P('M-7 -99 Q0 -97 7 -99 L7 -97 Q0 -95 -7 -97Z',b)
def cap(c,b): return P('M-9 -95 Q-11 -102 0 -102.500 Q11 -102 9 -95 L8 -93 H-8Z',c)+P('M-8 -94 Q0 -91 8 -94 L7 -91.500 Q0 -89 -7 -91.500Z',b)
def top(c,b): return P('M-6.500 -112 H6.500 L6 -97 H-6Z',c)+P('M-12 -97 Q0 -93.500 12 -97 Q11 -94 0 -93.500 Q-11 -94 -12 -97Z',c)+R(-6.2,-100.5,12.4,2.6,b)
HEAD=E(0,-93,5.6,6.8,'currentColor')+R(-2.6,-88,5.2,7,'currentColor')
def man(x,y,h,c='#0A0C10',hat=None,band='#444',coat=False,rim=None,side=1,walk=False,r=0,arms='down',skin=None):
    b='<g color="'+c+'" fill="'+c+'">'
    b+=HEAD if not skin else HEAD.replace('currentColor',skin)
    if coat: b+='<path d="M-3 -84 H3 Q13 -83 15 -75 L18 -47 Q18 -43 15 -43 L14 -44 L16 -22 Q0 -17 -16 -22 L-14 -44 L-15 -43 Q-18 -43 -18 -47 L-15 -75 Q-13 -83 -3 -84Z"/>'
    else:
        b+='<path d="M-3 -84 H3 Q12 -83 13.500 -77 L11 -66 L10 -44 H-10 L-11 -66 L-13.500 -77 Q-12 -83 -3 -84Z"/>'
        if arms=='down': b+='<path d="M-13.500 -78 L-17 -47 Q-17 -43 -14.500 -43 Q-12.500 -43.500 -12.500 -46 L-9 -72Z M13.500 -78 L17 -47 Q17 -43 14.500 -43 Q12.500 -43.500 12.500 -46 L9 -72Z"/>'
        if arms=='up': b+='<path d="M-13 -80 L-20 -97 L-16 -115 L-12.500 -114.500 L-15 -97 L-7 -80Z M13 -80 L20 -97 L16 -115 L12.500 -114.500 L15 -97 L7 -80Z"/>'
        if arms=='out': b+='<path d="M-12 -82 L-38 -84 L-38 -80 L-11 -74Z M12 -82 L38 -84 L38 -80 L11 -74Z"/>'
    b+='<path d="M-2 -46 L-12 -2 Q-15 0 -17 0 H-8 L4 -40Z M0 -46 L9 -24 L14 -2 Q17 0 20 0 H10 L4 -22 L-3 -38Z"/>' if walk else '<path d="M-10 -46 L-8.500 -2 Q-11 0 -12 0 H-2.500 L-.6 -40 L.6 -40 L2.500 0 H12 Q11 0 8.500 -2 L10 -46Z"/>'
    b+='</g>'
    if hat: b+={'f':hatF,'c':cap,'t':top}[hat](c,band)
    if rim:
        d='M4 -98.500 Q6.500 -94 4.500 -88.500 M5 -83.500 Q13 -83 14.500 -75 L17.500 -47' if coat else 'M4 -98.500 Q6.500 -94 4.500 -88.500 M4 -83.500 Q12 -83 13.500 -77 L16.500 -47 M10 -42 L8.700 -3'
        if arms!='down' and not coat: d='M4 -98.500 Q6.500 -94 4.500 -88.500 M10 -72 L10 -44 L8.700 -3'
        b+=L(d,rim,1.6)
    return at(x,y,h/100,b,mx=side,r=r)
def woman(x,y,h,c='#0A0C10',hair=None,rim=None,side=1,long=True):
    hl=20 if long else 45
    b=P('M-6.500 -94 Q-7 -101.500 0 -101.500 Q7 -101.500 6.500 -94 Q8 -86 8 -80 H-8 Q-8 -86 -6.500 -94Z',hair or c)
    b+=P('M-3 -86 H3 V-82 Q10 -81 11 -76 L14 -50 Q13 -46 11 -48 L8 -68 L6.500 -58 '+(f'Q12 -35 15 -6 Q0 -1 -15 -6 Q-12 -35' if long else 'L13 -34 Q0 -30 -13 -34 L')+' -6.500 -58 L-8 -68 L-11 -48 Q-13 -46 -14 -50 L-11 -76 Q-10 -81 -3 -82Z',c)
    if not long: b+=P('M-7 -35 L-5 0 H-1.500 L-.5 -34Z M7 -35 L5 0 H1.500 L.5 -34Z',c)
    if rim: b+=L('M5 -100 Q7.500 -95 8 -82 M9 -79 Q11 -78 11.500 -74 L14 -50'+(' M7 -57 Q12 -35 15 -6' if long else ''),rim,1.6)
    return at(x,y,h/100,b,mx=side)
def run(x,y,h,c='#0A0C10',shirt=None,rim=None,side=1,skin=None):   # coureur de profil vers la droite
    k=skin or c;s=shirt or c
    b=E(12,-92,5.6,6.6,k)+P('M8 -88 L13 -86 L10 -80 L5 -82Z',k)
    b+=L('M5 -77 L-9 -68 L-17 -55',k,5)      # bras arrière
    b+=L('M-3 -45 L-14 -27 L-33 -25 L-37 -19',k,6.4)+L('M0 -45 L17 -34 L15 -12 L20 -4 L27 -4',k,6.8)
    b+=P('M1 -84 Q10 -84 11 -78 L5 -46 Q-2 -42 -7 -47 L-3 -78Z',s)+P('M5 -48 Q-3 -44 -8 -49 L-10 -34 L-2 -32 L14 -30 L18 -37Z',s if shirt else c)
    b+=L('M7 -77 L16 -63 L28 -70',k,5)
    if rim: b+=L('M14 -98.500 Q19 -95 17.500 -88 M11 -76 L6 -50',rim,1.4)
    return at(x,y,h/100,b,mx=side)
def climber(x,y,h,c='#0A0C10',jk='#D8402A',rim=None,side=1,pack=True):
    b=(P('M-15 -80 Q-19 -78 -18 -56 Q-17 -50 -9 -51 V-82Z','#20242C') if pack else '')+P('M-9 -46 L-14 -4 H-5 L1 -34 L11 -22 L9 -3 H18 L20 -26 L8 -47Z',c)+P('M-10 -82 Q0 -87 8 -82 L10 -46 H-10Z',jk)+L('M5 -78 L17 -66 L23 -52',jk,6)+L('M24 -58 L28 0 M19 -60 L30 -57',c,2)+C(0,-91,7,jk)+E(3,-91,3.6,4.6,c)
    if rim: b+=L('M6 -97 Q9 -92 7 -86 M9 -80 L20 -67',rim,1.4)
    return at(x,y,h/100,b,mx=side)
def sit(x,y,h,c='#0A0C10',rim=None,side=1): # assis par terre, genoux relevés, profil
    b=E(2,-60,6.6,8,c)+P('M-5 -55 Q-19 -48 -22 -22 Q-24 -4 -19 0 H2 Q6 -8 3 -20 Q8 -36 5 -48 Q4 -55 -1 -56Z',c)+L('M-9 -6 L16 -35',c,10)+L('M16 -35 L22 -5',c,8)+L('M22 -3 L32 -2.4',c,5)+L('M-2 -46 L8 -29 L23 -22',c,5.4)
    if rim: b+=L('M5 -67 Q9.5 -61 6.5 -53.5 M20 -34 L25.5 -9',rim,1.6)
    return at(x,y,h/70,b,mx=side)
def persp(vx,vy): return lambda x,y,k:(vx+(x-vx)*k,vy+(y-vy)*k)
def tree(x,y,h,c): return P(f'M{x} {y-h} L{x+h*.2:.1f} {y-h*.6:.1f} L{x+h*.1:.1f} {y-h*.6:.1f} L{x+h*.28:.1f} {y-h*.3:.1f} L{x+h*.14:.1f} {y-h*.3:.1f} L{x+h*.34:.1f} {y} H{x-h*.34:.1f} L{x-h*.14:.1f} {y-h*.3:.1f} L{x-h*.28:.1f} {y-h*.3:.1f} L{x-h*.1:.1f} {y-h*.6:.1f} L{x-h*.2:.1f} {y-h*.6:.1f}Z',c)
def skyline(y,c,seed=4,win=None,hmin=20,hmax=90,w0=10,w1=24):
    r=random.Random(seed);x=-4;s='';w=''
    while x<200:
        a=r.uniform(w0,w1);h=r.uniform(hmin,hmax);s+=f'M{x:.0f} {y} V{y-h:.0f} H{x+a:.0f} V{y}Z'
        if win: w+=''.join(f'M{x+3+i*4.5:.1f} {y-h+5+j*7:.1f} h2 v3 h-2Z' for i in range(int((a-4)/4.5)) for j in range(int((h-6)/7)) if r.random()<.33)
        x+=a+r.choice([0,0,1])
    return P(s,c)+(P(w,win,.85) if win else '')
def norm(s):  # identifiants courts au format attendu par l'app
    return s.replace('\n','')
OUT={}
def put(k,s): OUT[k]=norm(s)
def save(f): json.dump(OUT,open(f,'w'),ensure_ascii=False);print(len(OUT),{k:len(v) for k,v in OUT.items()})
