from lib import *
# le grand arbre et le mot DIG, au soleil couchant, le camp vient d'être quitté
sky([(0,'#f9c26b'),(.22,'#e86a3c'),(.55,'#6c3a6e'),(1,'#1d2352')],1,lo=-.02,hi=.4)
earth=mat('#8a3a1c',.95,bump=.8,scale=14,var=.4,vscale=1.6)
ground(-1.35,earth,amp=.12,fr=.45,fine=.025,sub=260)
bark=mat('#4a2c1c',.9,bump=1,scale=16,var=.55,vscale=6)
def limb(pts,r0,r1,m=bark):
    n=len(pts); tube(pts,1.0,m,taper=[r0+(r1-r0)*i/(n-1) for i in range(n)])
limb([(.55,1,-1.6),(.5,1,-.9),(.62,1,.0),(.5,1,.75),(.6,1.02,1.25)],.56,.24)
for a in range(6):
    ang=a*1.05; limb([(.55+.2*math.cos(ang),1+.2*math.sin(ang),-1.0),(.55+.8*math.cos(ang),1+.6*math.sin(ang),-1.42)],.2,.02)
branches=[[(.55,1,.8),(.0,1.1,1.5),(-.55,1,1.75),(-1.25,1.1,2.15)],[(.55,1,1.0),(1.1,1,1.65),(1.75,1.1,1.9)],[(.6,1,1.2),(.45,1.2,2.0),(.1,1.1,2.55)],
          [(.55,1,1.15),(.95,.9,2.1),(1.35,1,2.6)],[(-.2,1.08,1.6),(-.5,1,2.3),(-.75,1,2.65)]]
for b in branches: limb(b,.17,.025)
leafs=[mat(c,.7) for c in ('#55611f','#727524','#8d7a22','#3c4a1c')]
def leaf_mesh(m):
    me=bpy.data.meshes.new('l'); me.from_pydata([(-.09,0,0),(0,-.028,.006),(.1,0,0),(0,.028,.006)],[],[(0,1,2,3)]); me.materials.append(m); return me
lm=[leaf_mesh(m) for m in leafs]
for b in branches:
    for p in b[1:]:
        for c in range(3):
            cx,cy,cz=p[0]+random.gauss(0,.22),p[1]+random.gauss(0,.2),p[2]+random.gauss(.1,.14)
            for i in range(230):
                o=link(bpy.data.objects.new('lf',random.choice(lm))); o.location=(cx+random.gauss(0,.2),cy+random.gauss(0,.2),cz+random.gauss(0,.09))
                o.rotation_euler=(random.uniform(-1,1),random.uniform(-1.4,1.4),random.random()*6.3); s=random.uniform(.7,1.2); o.scale=(s,s,s)
# le mot taillé dans l'écorce
wood=mat('#e6bd80',.8,bump=.9,scale=25,var=.35,vscale=8)
box((.72,.16,.62),(.55,.46,-.05),wood,bev=.14,rot=(0,math.radians(3),0))
text('DIG',.48,(.55,.37,-.06),mat('#2a130a',.9),ext=.012)
# camp abandonné : braises, gamelle, traces
stone=mat('#6d3a26',.9,bump=1,scale=12)
for i in range(130):
    r=random.uniform(.02,.1)*(1 if i>12 else 2)
    box((r*1.5,r*1.2,r),(random.uniform(-2.6,2.6),random.uniform(-3.5,3),-1.33),stone,rot=(random.random(),random.random(),random.random()*3),bev=r*.35)
char=mat('#1a0f0c',.9,bump=1,scale=30)
for a in range(7):
    tube([(-.95+.22*math.cos(a),-.6+.22*math.sin(a),-1.28),(-.95-.05*math.cos(a),-.6,-1.18)],.035,char)
for i in range(30):
    box((.03,.03,.03),(-.95+random.gauss(0,.09),-.6+random.gauss(0,.09),-1.27),mat('#ff7a1a',emit='#ff5a10',estr=6),bev=.008)
grass=mat('#c89a4a',.8)
for i in range(90):
    x,y=random.uniform(-3,3),random.uniform(-3.5,4)
    for k in range(9):
        tube([(x,y,-1.36),(x+random.gauss(0,.09),y+random.gauss(0,.09),-1.36+random.uniform(.08,.26))],.006,grass,taper=[1,.1])
disc=mat('#fff2cf',emit='#ffdf9a',estr=2.2); cyl(1.15,.05,(-3.3,22,.9),disc,rot=(math.pi/2,0,0),n=96)
sun((.65,-.3,-.3),4.2,'#ffb060',3); area((-3,-6,2),(.3,1,0),140,'#d9b0ff',3); area((.5,-2.5,.4),(.55,1,-.1),25,'#ffd0a0',1)
render(cam_z=1.0,look_z=.25)
