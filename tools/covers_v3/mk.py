import json,math,sys
geo=json.load(open('geo.json'))
def S(id,c0,c1,defs,body):
    return (f'<svg viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="g{id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>{defs}</defs><rect width="200" height="300" fill="url(#g{id})"/>{body}</svg>').replace('\n','')
def lg(i,*st,x1=0,y1=0,x2=0,y2=1): return f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a}"' if a<1 else '')+'/>' for o,c,a in [(s+(1,))[:3] for s in st])+'</linearGradient>'
def rg(i,cx,cy,r,*st): return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a}"' if a<1 else '')+'/>' for o,c,a in [(s+(1,))[:3] for s in st])+'</radialGradient>'
C={}
# ---------- Buzz Aldrin : la visière
flag='<g transform="translate(122 96) skewY(6)"><rect x="-1.2" y="-1" width="1.5" height="38" fill="#FFF3CF"/><rect width="25" height="15" fill="#F3E9D6"/>'+''.join(f'<rect y="{y:.2f}" width="25" height="1.9" fill="#B3262C"/>' for y in (0,4.35,8.7,13.1))+'<rect width="10.5" height="8.2" fill="#24345F"/>'+''.join(f'<circle cx="{x}" cy="{y}" r=".6" fill="#fff"/>' for y in (1.8,4.1,6.4) for x in (2,4.4,6.8,9))+'</g>'
C['pt28']=S('Al','#0B0F1C','#1B1E27',
 rg('AlH','.36','.26','.85',(0,'#FFFFFF'),(.5,'#DCDDE2'),(.8,'#8E929E'),(1,'#4A4E5A'))+lg('AlV',(0,'#1A0F04'),(.34,'#6B3E0C'),(.58,'#D08A1E'),(.8,'#F4C75A'),(1,'#A8650F'))+lg('AlG',(0,'#FFE9A8'),(1,'#A8620E'))+lg('AlS',(0,'#D9DBE1'),(1,'#5A5E69'))+'<clipPath id="AlC"><rect x="35" y="62" width="130" height="118" rx="56"/></clipPath>',
 ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".8"/>' for x,y,r in [(14,46,.9),(30,82,.6),(186,60,.9),(176,34,.7),(60,30,.6),(12,140,.7),(190,128,.6),(128,24,.8)])
 +'<path d="M8 300 Q10 222 52 204 L148 204 Q190 222 192 300Z" fill="url(#AlS)"/><path d="M38 236 L46 300 M162 236 L154 300" stroke="#4A4E5A" stroke-width="2" opacity=".7"/><rect x="42" y="190" width="116" height="19" rx="9" fill="#9BA0AC"/><rect x="42" y="190" width="116" height="7" rx="3.5" fill="#E9EAEE"/>'
 +'<path d="M100 30 C152 30 184 70 184 122 C184 166 160 198 100 198 C40 198 16 166 16 122 C16 70 48 30 100 30Z" fill="url(#AlH)"/>'
 +'<rect x="29" y="56" width="142" height="130" rx="62" fill="#3B3F4A"/><rect x="35" y="62" width="130" height="118" rx="56" fill="url(#AlV)"/>'
 +'<g clip-path="url(#AlC)"><path d="M30 136 Q100 112 170 136 V190 H30Z" fill="url(#AlG)"/><g transform="translate(34 -2)"><circle cx="66" cy="84" r="6.5" fill="#5FA8D8"/><path d="M61.500 81 Q65 78.500 69 81 Q67 85 63 84.500Z M66 87 Q70 86 71 88 Q69 90 66 90Z" fill="#EAF4F7"/><path d="M66 77.500 A6.500 6.500 0 0 1 66 90.500 A9 9 0 0 0 66 77.500Z" fill="#0b1524" opacity=".55"/></g>'
 # module
 +'<g fill="#3A2206"><path d="M50 126 L55 113 H71 L76 126 Z"/><path d="M56 113 L58 104 H68 L70 113Z"/><path d="M50 126 L43 138 H47 L54 126Z M76 126 L83 137 H79 L72 126Z M61 126 L60 139 H66 L65 126Z"/></g><path d="M57 116 H69 V122 H57Z" fill="#8A5A18"/>'
 +flag
 # astronaute et son ombre
 +'<path d="M100 157 L104 157 L142 184 L120 184Z" fill="#5C350A" opacity=".75"/><g fill="#FFF7E2"><rect x="93" y="118" width="18" height="21" rx="6"/><circle cx="102" cy="113.500" r="7"/><path d="M94 136 L93 158 H100 L102 143 L104 158 H111 L110 136Z"/><path d="M94 121 L86 135 L90 138 L97 128Z M110 121 L118 133 L114 137 L107 128Z"/></g><path d="M97.500 112 a4.500 4 0 0 1 9 0 a4.500 3.500 0 0 1 -9 0Z" fill="#5C350A"/><path d="M104 118 h7 v20 h-7Z" fill="#C99A4E" opacity=".55"/></g>'
 +'<path d="M48 104 Q54 76 86 69" fill="none" stroke="#FFF6D8" stroke-width="4.500" stroke-linecap="round" opacity=".75"/><path d="M153 146 Q148 163 132 171" fill="none" stroke="#FFF6D8" stroke-width="2.500" stroke-linecap="round" opacity=".45"/>'
 +'<rect x="9" y="106" width="14" height="34" rx="6" fill="#7D818D"/><rect x="177" y="106" width="14" height="34" rx="6" fill="#4F535E"/>')
# ---------- Armstrong : l'ombre
rider='''<g><rect x="-3.2" y="-58" width="6.400" height="34" rx="3.200" fill="#0b0b0d"/><rect x="-1" y="-56" width="2" height="30" rx="1" fill="#8d9098"/><rect x="-3" y="26" width="6" height="36" rx="3" fill="#0b0b0d"/><rect x="-1" y="29" width="2" height="30" rx="1" fill="#8d9098"/>
<path d="M-22 -26 Q-23 -36 -14 -35 H14 Q23 -36 22 -26" fill="none" stroke="#101114" stroke-width="4" stroke-linecap="round"/>
<path d="M-9 18 Q-17 22 -15 38 Q-12 46 -7 41 L-3 26Z M9 18 Q17 14 14 0 L6 6Z" fill="#17181d"/><path d="M-15 36 l1 12 q4 4 7 0 l-1 -10Z" fill="#D9A583"/><path d="M-15 46 h8 v7 q-4 4 -8 0Z" fill="#F4F4F4"/>
<path d="M-17 -10 Q-25 -18 -22 -28 L-16 -28 Q-17 -19 -9 -12Z M17 -10 Q25 -18 22 -28 L16 -28 Q17 -19 9 -12Z" fill="#D9A583"/><circle cx="-19" cy="-29" r="4.200" fill="#17181d"/><circle cx="19" cy="-29" r="4.200" fill="#17181d"/>
<path d="M-19 -9 Q-17 -19 -7 -19 H7 Q17 -19 19 -9 L13 -3 Q13 10 10 25 Q0 31 -10 25 Q-13 10 -13 -3Z" fill="#FFD400"/><path d="M4 -19 H7 Q17 -19 19 -9 L13 -3 Q13 10 10 25 Q6 28 2 28 Q8 4 4 -19Z" fill="#D99A00"/><path d="M-8 12 H8 M-8 12 V24 M0 12 V27 M8 12 V24" stroke="#B98200" stroke-width="1" fill="none"/>
<path d="M0 -38 Q10 -37 9.500 -25 Q8 -14 0 -11 Q-8 -14 -9.500 -25 Q-10 -37 0 -38Z" fill="#F6F6F4"/><path d="M-4 -34 Q-6 -24 -2.500 -15 M4 -34 Q6 -24 2.500 -15 M0 -36 V-14" stroke="#23252b" stroke-width="2" fill="none" stroke-linecap="round"/></g>'''
syr='''<g fill="#0A0B0E"><rect x="0" y="-21" width="7" height="42" rx="3"/><rect x="6" y="-5" width="42" height="10"/><rect x="44" y="-24" width="7" height="48" rx="3"/><rect x="50" y="-16" width="82" height="32" rx="4"/><path d="M131 -9 L143 -5 V5 L131 9Z"/><rect x="142" y="-1.600" width="50" height="3.200"/></g><path d="M58 -10 H78 V10 H58Z" fill="#54565e"/><g stroke="#54565e" stroke-width="2.200"><path d="M88 -16 V-5 M98 -16 V-9 M108 -16 V-5 M118 -16 V-9"/></g>'''
C['pt43']=S('Ar','#4C4E58','#22232A',rg('ArL','.68','.36','.55',(0,'#FFE3A0',.42),(1,'#FFE9B0',0)),
 '<rect width="200" height="300" fill="url(#ArL)"/>'+''.join(f'<circle cx="{(i*73)%200}" cy="{(i*47)%300}" r="{.6+(i%3)*.35:.2f}" fill="{"#fff" if i%2 else "#000"}" opacity=".13"/>' for i in range(1,120))
 +'<path d="M186 42 V92 M186 124 V174 M186 206 V256" stroke="#F3F0E6" stroke-width="5" opacity=".85"/>'
 +f'<g transform="translate(136 96) rotate(131)">{syr}</g><g transform="translate(134 92) scale(1.02)">{rider}</g>')
# ---------- Mexico 1968
def fist(rim,mir=1):
    f=''.join(f'<rect x="{-33+i*16.500:.1f}" y="{[-27,-32,-31,-25][i]}" width="17.500" height="{[40,45,44,38][i]}" rx="8" fill="#0C0B0F"/>' for i in range(4))
    k=''.join(f'<path d="M{-29+i*16.500:.1f} {[-19,-24,-23,-17][i]} q4.500 -6.500 9.500 -1" fill="none" stroke="{rim}" stroke-width="2.200" stroke-linecap="round" opacity=".9"/>' for i in range(4))
    s=''.join(f'<path d="M{-16+i*16.500:.1f} {[-23,-28,-22][i]} V4" stroke="#3A2A2E" stroke-width="1.600"/>' for i in range(3))
    return f'''<g transform="scale({mir} 1)"><path d="M-33 -14 Q-36 18 -26 34 Q-22 42 -21 58 H22 Q23 42 28 32 Q36 14 33.500 -14Z" fill="#0C0B0F"/>{f}{s}{k}<path d="M-35 8 Q-36 -3 -25 -3 L8 1 Q17 3 16 11 Q14 19 5 18 L-9 18 Q-13 28 -20 32 Q-31 30 -35 8Z" fill="#17141A" stroke="#3A2A2E" stroke-width="1.600"/><path d="M-31 4 Q-29 0 -23 0 L6 4" fill="none" stroke="{rim}" stroke-width="2" stroke-linecap="round" opacity=".8"/><path d="M34.500 -12 Q36 14 28 32 Q23 42 22 56" fill="none" stroke="{rim}" stroke-width="2.400" stroke-linecap="round" opacity=".95"/></g>'''
def arm(x,y,s,mir,rim):
    return f'''<g transform="translate({x} {y}) scale({s})"><g transform="scale({mir} 1)"><path d="M-27 56 H28 L36 300 H-40Z" fill="#1C2A5A"/><path d="M10 56 H28 L36 300 H14Z" fill="#2C4186"/><path d="M-6 56 H2 L4 300 H-8Z" fill="#F0EBDD"/><path d="M-29 52 H30 V66 H-29Z" fill="#B3202A"/><path d="M-29 57.500 H30" stroke="#F0EBDD" stroke-width="2.500"/><path d="M28 66 L36 300" stroke="{rim}" stroke-width="2.400" opacity=".8"/></g>{fist(rim,mir)}</g>'''
def mast(x,y,s):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-2 0 H2 L4 160 H-4Z" fill="#2A0E10"/><rect x="-20" y="-16" width="40" height="24" rx="2" fill="#2A0E10"/>'+''.join(f'<circle cx="{-14+i*9.300:.1f}" cy="{-9+j*10}" r="3.400" fill="#FFF1C4"/>' for i in range(4) for j in range(2))+'</g>'
C['sp10']=S('Mx','#DE5F1E','#2A0A10',rg('MxG','.6','.3','.62',(0,'#FFC36A',.95),(.45,'#FF8A3A',.45),(1,'#FF8A3A',0))+rg('MxL','.5','.5','.5',(0,'#FFF1C4',.75),(1,'#FFF1C4',0)),
 '<rect width="200" height="300" fill="url(#MxG)"/><circle cx="24" cy="86" r="34" fill="url(#MxL)"/><circle cx="183" cy="112" r="24" fill="url(#MxL)"/>'+mast(24,88,.9)+mast(183,114,.6)
 +'<path d="M0 176 Q100 150 200 176 V300 H0Z" fill="#5A161A"/><path d="M0 188 Q100 162 200 188 V300 H0Z" fill="#3C0E14"/>'+''.join(f'<circle cx="{4+i*7.900+((j%2)*4):.1f}" cy="{188+j*8-14*math.sin(math.pi*(4+i*7.9)/200):.1f}" r="2.500" fill="{["#7A2A22","#8F3A28","#692020"][(i*3+j)%3]}"/>' for j in range(3) for i in range(25))
 +arm(56,116,.66,-1,'#FFB45E')+arm(128,84,1.16,1,'#FFC677'))
# ---------- La salamandre blanche
def spline(P,n=26):
    o=[];Q=[P[0]]+P+[P[-1]]
    for i in range(1,len(Q)-2):
        for k in range(n):
            t=k/n;o.append(tuple(.5*((2*Q[i][d])+(-Q[i-1][d]+Q[i+1][d])*t+(2*Q[i-1][d]-5*Q[i][d]+4*Q[i+1][d]-Q[i+2][d])*t*t+(-Q[i-1][d]+3*Q[i][d]-3*Q[i+1][d]+Q[i+2][d])*t**3) for d in (0,1)))
    return o+[P[-1]]
cl=spline([(139,62),(127,72),(108,78),(84,86),(70,104),(78,124),(102,134),(122,144),(124,162),(106,176),(78,178),(56,170)])
N=len(cl)
def wd(t):
    ks=[(0,1),(.02,9),(.07,12.5),(.12,11),(.16,8.2),(.24,11.5),(.36,13),(.48,11.5),(.55,9),(.62,7.8),(.8,5),(.93,2.4),(1,.4)]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if a<=t<=b:
            u=(t-a)/(b-a);u=u*u*(3-2*u);return x+(y-x)*u
def nor(i):
    a=cl[max(0,i-1)];b=cl[min(N-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;return (-dy/l,dx/l),(dx/l,dy/l)
def body(k=1,sh=0):
    L=[];R=[]
    for i in range(0,N,3):
        n,_=nor(i);w=wd(i/(N-1))*k;L.append((cl[i][0]+n[0]*(w+sh),cl[i][1]+n[1]*(w+sh)));R.append((cl[i][0]-n[0]*(w-sh),cl[i][1]-n[1]*(w-sh)))
    p=L+R[::-1];return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+'Z'
def leg(t,side,fw):
    i=int(t*(N-1));n,d=nor(i);n=(n[0]*side,n[1]*side);w=wd(t)
    P=lambda a,b:(cl[i][0]+n[0]*a+d[0]*b,cl[i][1]+n[1]*a+d[1]*b)
    a,b,c=P(w*.5,0),P(w+9,fw*5),P(w+16,-fw*7)
    s=f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{b[0]:.1f} {b[1]:.1f} {c[0]:.1f} {c[1]:.1f}" stroke-width="7.500"/>'
    for g in (-1.05,-.35,.35,1.05):
        vx,vy=c[0]-b[0],c[1]-b[1];l=math.hypot(vx,vy);vx/=l;vy/=l;x,y=vx*math.cos(g)-vy*math.sin(g),vx*math.sin(g)+vy*math.cos(g)
        s+=f'<path d="M{c[0]:.1f} {c[1]:.1f} L{c[0]+x*9:.1f} {c[1]+y*9:.1f}" stroke-width="3"/>'
    return s
legs=leg(.2,1,1)+leg(.2,-1,1)+leg(.5,1,-1)+leg(.5,-1,-1)
n0,d0=nor(8);h=cl[int(.055*(N-1))]
eye=lambda s:(h[0]+n0[0]*7.6*s,h[1]+n0[1]*7.6*s)
sal=lambda c:f'<g fill="none" stroke="{c}" stroke-linecap="round" stroke-linejoin="round">{legs}</g><path d="{body()}" fill="{c}"/>'
back='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in cl[int(.13*N):int(.9*N):4])
C['fa15']=S('Sa','#5C110D','#1A0405',lg('SaK',(0,'#D9A866'),(1,'#9C6A34'))+rg('SaG','.5','.42','.5',(0,'#FF6A3A',.5),(1,'#FF7A4A',0)),
 '<rect width="200" height="300" fill="url(#SaG)"/><g transform="rotate(-7 100 122)"><rect x="24" y="50" width="164" height="158" rx="3" fill="#000" opacity=".4"/><rect x="16" y="40" width="164" height="158" rx="3" fill="url(#SaK)"/><path d="M16 40 L46 62 V176 L16 198Z" fill="#000" opacity=".07"/><path d="M16 40 L46 62 H150 L180 40" fill="none" stroke="#7E5224" stroke-width="1.200" opacity=".7"/><path d="M46 62 V176 M150 62 V176 M16 198 L46 176 H150 L180 198" fill="none" stroke="#7E5224" stroke-width="1" opacity=".35"/>'
 +'<path d="M98 40 V198 M16 119 H180" stroke="#5A3613" stroke-width="5.500" opacity=".45" transform="translate(2 2.500)"/><path d="M98 40 V198 M16 119 H180" stroke="#F1E3C4" stroke-width="4"/><path d="M98 40 V198 M16 119 H180" stroke="#A98553" stroke-width="4" stroke-dasharray="1.200 4" opacity=".8"/></g>'
 +f'<g transform="translate(4 6)" opacity=".42">{sal("#2B1204")}</g>{sal("#F7F3EA")}<path d="{back}" fill="none" stroke="#C9BFAE" stroke-width="2.200" stroke-linecap="round" stroke-dasharray=".1 6.500"/>'
 +''.join(f'<circle cx="{eye(s)[0]:.1f}" cy="{eye(s)[1]:.1f}" r="3.300" fill="#120505"/><circle cx="{eye(s)[0]+.9:.1f}" cy="{eye(s)[1]-1:.1f}" r="1" fill="#fff"/>' for s in (1,-1)))
# ---------- Gouzenko : le couloir
V=(100,98)
def q(x,y,k): return (V[0]+(x-V[0])*k,V[1]+(y-V[1])*k)
def poly(P,f,o=''): return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+f'Z" fill="{f}"{o}/>'
X0,X1,Y0,Y1=-60,260,-60,330   # section du couloir au premier plan
def door(side,ka,kb):
    x=X0 if side<0 else X1;top=20;s=''
    # porte sur le mur : hauteur de top a Y1
    s+=poly([q(x,top-14,ka),q(x,top-14,kb),q(x,Y1,kb),q(x,Y1,ka)],'#0E2A2B')
    m=(ka-kb)*.09;a,b=ka-m,kb+m*.7
    s+=poly([q(x,top,a),q(x,top,b),q(x,Y1,b),q(x,Y1,a)],'#6A2B1E')
    c=(a-b)
    for u,v in ((.12,.44),(.52,.9)):
        s+=poly([q(x,top+u*(Y1-top),a-c*.18),q(x,top+u*(Y1-top),b+c*.18),q(x,top+v*(Y1-top),b+c*.18),q(x,top+v*(Y1-top),a-c*.18)],'#4C1C14')
    kx=q(x+(3 if side<0 else -3),top+.5*(Y1-top),b+c*.1 if side<0 else b+c*.1);s+=f'<circle cx="{kx[0]:.1f}" cy="{kx[1]:.1f}" r="{3.4*(a+b)/2:.1f}" fill="#E9B44A"/>'
    return s
B=.27
def sheet(x,y,w,r,o=1): return f'<g transform="translate({x} {y}) rotate({r})" opacity="{o}"><path d="M{-w} {-w*.42} L{w} {-w*.42} L{w*1.1:.1f} {w*.42} L{-w*1.1:.1f} {w*.42}Z" fill="#F4ECD8"/><path d="M{-w*.7:.1f} {-w*.16:.1f} H{w*.7:.1f} M{-w*.75:.1f} {w*.12:.1f} H{w*.4:.1f}" stroke="#8A7F6A" stroke-width="{w*.09:.1f}"/></g>'
bx0,by0=q(X0,Y0,B);bx1,by1=q(X1,Y1,B)
C['es30']=S('Go','#1F5A58','#071718',lg('GoF',(0,'#C9A25A'),(.35,'#6B5A3A'),(1,'#141B1A'))+rg('GoL','.5','.5','.5',(0,'#FFE7A8',.9),(1,'#FFE7A8',0))+lg('GoW',(0,'#143D3D'),(1,'#2F7C78'),x2=1,y2=0)+lg('GoX',(0,'#2F7C78'),(1,'#143D3D'),x2=1,y2=0),
 poly([(X0,Y0),q(X0,Y0,B),q(X0,Y1,B),(X0,Y1)],'url(#GoW)')+poly([(X1,Y0),q(X1,Y0,B),q(X1,Y1,B),(X1,Y1)],'url(#GoX)')+poly([(X0,Y0),q(X0,Y0,B),q(X1,Y0,B),(X1,Y0)],'#0C2B2C')+poly([(X0,Y1),q(X0,Y1,B),q(X1,Y1,B),(X1,Y1)],'url(#GoF)')
 +poly([q(X0,Y0,B),q(X1,Y0,B),q(X1,Y1,B),q(X0,Y1,B)],'#3A908A')
 +f'<circle cx="100" cy="66" r="46" fill="url(#GoL)"/><path d="M92 {by0:.1f} H108 L112 {by0+5:.1f} H88Z" fill="#FFF3CF"/>'
 +f'<rect x="80" y="74" width="40" height="{by1-74:.1f}" fill="#0E2A2B"/><rect x="83" y="77" width="34" height="{by1-77:.1f}" fill="#7A3322"/><rect x="88" y="82" width="24" height="30" fill="#5A2217"/><rect x="88" y="118" width="24" height="{by1-124:.1f}" fill="#5A2217"/>'
 +door(-1,.92,.66)+door(1,.92,.66)+door(-1,.54,.41)+door(1,.54,.41)
 +'<path d="M84 206 L116 206 L132 250 L70 250Z" fill="#050d0d" opacity=".5"/>'
 # homme de dos, manteau et chapeau
 +'<path d="M96 52 H104 L108 56 H92Z" fill="#FFF3CF"/><g transform="translate(17 32) scale(.83)"><g fill="#0A1213"><path d="M86 170 L85 206 Q80 210 78 212 H97 L99 176 L101 176 L103 212 H122 Q120 210 115 206 L114 170Z"/><path d="M91 92 H109 L111 101 Q127 104 129 118 L134 152 Q135 161 128 162 L122 160 L121 142 L125 188 Q100 195 75 188 L79 142 L78 160 L72 162 Q65 161 66 152 L71 118 Q73 104 89 101Z"/><ellipse cx="100" cy="82" rx="12" ry="14"/><path d="M76 75 Q84 80 100 80 Q116 80 124 75 Q121 69 112 68 L110 56 Q109 51 100 53 Q91 51 90 56 L88 68 Q79 69 76 75Z"/></g><path d="M88.500 65 Q100 69 111.500 65 L112 69.500 Q100 73.500 88 69.500Z" fill="#8A3A24"/><path d="M100 150 V190 M79 142 L81 124 M121 142 L119 124" stroke="#24494A" stroke-width="1.500" fill="none"/><path d="M110 56 L112 68 Q121 69 124 75 M112 84 Q111 92 109 95 M112 102 Q127 105 129 118 L134 152" fill="none" stroke="#FFD98A" stroke-width="2.200" stroke-linecap="round" opacity=".95"/><circle cx="130" cy="161" r="5" fill="#D9A583"/><path d="M122 160 L146 154 L152 176 L128 182Z" fill="#F4ECD8"/><path d="M129 164 L143 160.500 M130.500 169 L144.500 165.500 M132 174 L141 172" stroke="#8A7F6A" stroke-width="1.400"/></g>'
 +sheet(70,178,8,10)+sheet(140,186,9,-14)+sheet(52,200,12,12)+'')
# ---------- Wegener
af,sa=geo['af'],geo['sa']
C['sc03']=S('We','#123E5E','#04101E',rg('WeO','.44','.40','.6',(0,'#2C86A8',.8),(1,'#2C86A8',0))+rg('WeH','.5','.5','.5',(0,'#FFF0B0'),(.3,'#FF9A2E',.95),(1,'#FF5A1E',0))+lg('WeA',(0,'#F0DCA8'),(1,'#B98A48'),x2=1)+lg('WeS',(0,'#D8B878'),(1,'#F0DCA8'),x2=1,y2=0)+rg('WeN','.5','.5','.5',(0,'#fff'),(.55,'#fff'),(1,'#000'))+'<mask id="WeM" maskUnits="userSpaceOnUse" x="0" y="0" width="200" height="300"><ellipse cx="102" cy="122" rx="40" ry="66" fill="url(#WeN)" transform="rotate(-22 102 122)"/></mask><path id="WeA1" d="'+af+'"/><path id="WeB1" d="'+sa+'"/><g id="WeP"><use href="#WeA1"/><use href="#WeB1"/></g>',
 '<rect width="200" height="300" fill="url(#WeO)"/>'
 +''.join(f'<use href="#WeP" fill="none" stroke="#9FE0F0" stroke-width="{w}" stroke-linejoin="round" opacity="{o}"/>' for w,o in ((26,.05),(16,.07),(8,.1)))
 +'<g mask="url(#WeM)">'+''.join(f'<use href="#WeP" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" opacity="{o}"/>' for c,w,o in [('#FF5A1E',x,.09) for x in (30,27,24,21,18)]+[('#FF8A2A',x,.2) for x in (15,12.5,10,8)]+[('#FFD070',5,.8),('#FFF3C8',2.4,1)])+'</g>'
 +f'<use href="#WeA1" fill="#5A3A1A" transform="translate(2 4)"/><use href="#WeB1" fill="#5A3A1A" transform="translate(-2 4)"/><use href="#WeA1" fill="url(#WeA)"/><use href="#WeB1" fill="url(#WeS)"/>'
 +f'<use href="#WeP" fill="none" stroke="#FFF3D0" stroke-width="1.200" stroke-linejoin="round"/>')
json.dump(C,open('new.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in C.items()})
