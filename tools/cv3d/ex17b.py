from lib import *
# la nuit, à la lampe : la cache déterrée, vide de provisions à partager
sky([(0,'#3a2a4a'),(.3,'#141b3d'),(1,'#05070f')],1,lo=-.05,hi=.4)
earth=mat('#7c3418',.95,bump=.9,scale=14,var=.4,vscale=1.6)
def soil(x,y):
    h=.08*noise.fractal(Vector((x*.5,y*.5,0)),1,2,4)
    d=math.hypot(x*.9,(y+.4)*1.1)
    if d<1.0: h-=.75*min(1,(1.0-d)*4)
    elif d<1.7: h+=.22*math.sin((d-1.0)/.7*math.pi)*(1+.6*noise.noise(Vector((x*3,y*3,1))))
    return h
v=[];f=[];S=300
for j in range(S+1):
    for i in range(S+1):
        u,w=i/S*2-1,j/S*2-1; x,y=15*u*abs(u),15*w*abs(w)
        v.append((x,y,-1.0+soil(x,y)+.015*noise.noise(Vector((x*9,y*9,0)))))
for j in range(S):
    for i in range(S):
        a=j*(S+1)+i; f.append((a,a+1,a+S+2,a+S+1))
mesh(v,f,earth)
wood=mat('#8a5a2c',.7,bump=.5,scale=20,var=.45,vscale=5); iron=mat('#2a2624',.45,metal=.8,bump=.4)
for k in range(3): box((1.15,.08,.2),(0,-.85,-1.55+k*.21),wood); box((1.15,.08,.2),(0,-.05,-1.55+k*.21),wood)
for x in (-.55,.55): box((.09,.85,.62),(x,-.45,-1.34),wood); box((.07,.9,.05),(x,-.45,-1.02),iron)
for k in range(3): box((1.15,.08,.22),(-.1,.14+k*.08,-.9+k*.2),wood,rot=(math.radians(-32),math.radians(5),0),bev=.03)
for x in (-.45,.25): box((.09,.05,.68),(x,.16,-.68),iron,rot=(math.radians(-24),math.radians(5),0))
tin=mat('#9a9288',.35,metal=1,bump=.3)
for x,y in ((-.28,-.4),(.05,-.55),(.32,-.3)): cyl(.14,.34,(x,y,-1.12),tin)
# le tronc marqué
bark=mat('#4a2c1c',.9,bump=1,scale=16,var=.55,vscale=6)
tube([(.95,2.2,-1.3),(.85,2.2,.2),(1.0,2.2,1.5),(.8,2.2,4.5)],1.0,bark,taper=[.75,.55,.48,.4])
tube([(.9,2.2,1.4),(-.2,2.3,2.2),(-1.6,2.2,2.5)],1.0,bark,taper=[.22,.12,.03])
box((.86,.2,.95),(.9,1.62,.45),mat('#d9a96c',.8,bump=.9,scale=25,var=.35,vscale=8),bev=.18)
text('DIG',.55,(.9,1.5,.5),mat('#24100a',.9),ext=.012)
steel=mat('#57514b',.4,metal=1)
tube([(-1.35,-.5,-.85),(-1.55,-.3,.55)],.045,wood); box((.36,.06,.42),(-1.32,-.53,-1.0),steel,rot=(0,math.radians(-8),0),bev=.03)
# lanterne
brass=mat('#8a6a30',.35,metal=1); glow=mat('#ffd27a',emit='#ffb040',estr=9)
lx,ly=1.35,-1.0
cyl(.2,.07,(lx,ly,-.82),brass); cyl(.09,.3,(lx,ly,-.62),glow); cyl(.19,.1,(lx,ly,-.4),brass,r2=.07)
for a in range(4): tube([(lx+.15*math.cos(a*1.57),ly+.15*math.sin(a*1.57),-.8),(lx+.15*math.cos(a*1.57),ly+.15*math.sin(a*1.57),-.43)],.012,brass)
pl=bpy.data.lights.new('p','POINT'); pl.energy=130; pl.color=lin('#ffac4a'); pl.shadow_soft_size=.12
o=link(bpy.data.objects.new('p',pl)); o.location=(lx-.25,ly-.15,-.45)
for i in range(120):
    x,y=random.uniform(-3,3),random.uniform(-3,3); r=random.uniform(.02,.09)
    if math.hypot(x,y+.4)>1.15: box((r*1.4,r,r),(x,y,-.98+soil(x,y)),earth,rot=(random.random(),0,random.random()*3),bev=r*.35)
for i in range(130):
    cyl(random.uniform(.008,.02),.005,(random.uniform(-5,5),14,random.uniform(.5,6)),mat('#ffffff',emit='#dfe6ff',estr=3),rot=(math.pi/2,0,0),n=8,bev=0)
sun((-.4,.3,-.6),1.1,'#6f8cff',4); area((0,-4,3),(0,0,-.5),60,'#ffc890',2)
render(cam_z=3.3,look_z=-.05,exposure=.35)
