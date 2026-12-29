from lib import *
# huit chaises face au juge immense : la salle d'audience
sky([(0,'#120808'),(1,'#1c0d0c')])
dark=mat('#3b1a10',.35,.45,bump=.2,scale=18,var=.45,vscale=2.5); floor=mat('#5a2c17',.28,.45,bump=.15,scale=14,var=.45,vscale=2)
ground(-1.45,floor,sub=40)
for x in range(-16,17): box((.012,30,.004),(x*.45,0,-1.448),mat('#1a0a06',.8),bev=0)
for x in range(-7,8): box((.86,.2,7),(x*.9,5.4,1.5),dark,bev=.05)
# le banc du juge, très haut
box((3.7,1.0,1.85),(0,3.1,-.52),dark,bev=.05); box((4.0,1.2,.2),(0,3.05,.5),dark,bev=.05)
for x in (-1.2,0,1.2): box((.9,.05,1.25),(x,2.57,-.55),dark,bev=.07)
gold=mat('#c8962f',.3,metal=1)
box((4.02,.04,.05),(0,2.43,.5),gold)
leather=mat('#7e1c16',.35,.5,bump=.5,scale=22)
box((1.2,.3,1.7),(0,3.5,1.35),dark,bev=.3); box((.9,.3,1.35),(0,3.38,1.38),leather,bev=.25)
for x in (-.22,.22):
    for z in (1.0,1.35,1.7): cyl(.03,.03,(x,3.22,z),gold,rot=(math.pi/2,0,0))
def gavel(loc,rot):
    g=link(bpy.data.objects.new('g',None)); g.location=loc; g.rotation_euler=rot
    w=mat('#8b4a20',.25,.5,bump=.15,scale=30,var=.4,vscale=8)
    for o in (cyl(.17,.55,(0,0,0),w,rot=(0,math.pi/2,0),bev=.05), cyl(.19,.07,(.2,0,0),gold,rot=(0,math.pi/2,0)), cyl(.19,.07,(-.2,0,0),gold,rot=(0,math.pi/2,0)), cyl(.055,.9,(0,0,-.55),w)): o.parent=g
gavel((1.2,2.75,.82),(0,math.radians(78),0))
# huit chaises, dont une ligotée
wood=mat('#9a5a28',.3,.5,bump=.2,scale=25,var=.4,vscale=5)
def chair(x,y,s=1.0):
    g=link(bpy.data.objects.new('ch',None)); g.location=(x,y,-1.45); g.scale=(s,s,s)
    parts=[box((.07,.07,.5),(a,b,.25),wood) for a in (-.2,.2) for b in (-.2,)]
    parts+=[box((.07,.07,1.1),(a,.2,.55),wood) for a in (-.2,.2)]
    parts+=[box((.5,.5,.07),(0,0,.52),wood), box((.44,.05,.16),(0,.2,1.0),wood), box((.44,.04,.08),(0,.2,.76),wood)]
    for o in parts: o.parent=g
for i,x in enumerate((-1.55,-1.04,-.53,-.02,.49,1.0,1.51)): chair(x,1.15,.82)
chair(.12,-1.0,1.28)
rope=mat('#d8bd86',.85,bump=1,scale=60)
for k in range(5):
    z=-1.45+1.28*(.62+k*.075)
    tube([(.12-.31,-1.0+.2,z),(.12,-1.0+.16,z-.03),(.12+.31,-1.0+.2,z+.015),(.12+.3,-1.0+.34,z),(.12,-1.0+.35,z),(.12-.3,-1.0+.34,z),(.12-.31,-1.0+.2,z)],.022,rope)
cloth=mat('#efe9dc',.8,bump=.6,scale=40,sheen=.5)
box((.62,.09,.15),(.12,-.74,-.17),cloth,bev=.04,rot=(0,math.radians(-4),0))
tube([(.42,-.74,-.2),(.55,-.82,-.45),(.5,-.85,-.72)],.035,cloth,taper=[1.3,1,.5])
spot((-1.2,-3.6,4.6),(.1,-.8,-.7),900,'#ffdca8',angle=30,blend=.7)
spot((0,.2,5.5),(0,2.6,0),900,'#ffb980',angle=55)
spot((4.5,.5,3),(0,.8,-1),500,'#ff7a58',angle=40); area((-4,-3,2),(0,0,0),50,'#8fa6ff',3)
fog(.015)
render(cam_z=1.9,look_z=.0,exposure=.95)
