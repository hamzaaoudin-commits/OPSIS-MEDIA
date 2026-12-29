from lib import *
# le marteau s'abat et le bloc éclate
sky([(0,'#3a0d0b'),(.5,'#8e1d16'),(1,'#1a0606')],1,lo=-.3,hi=.4)
desk=mat('#2c140c',.22,.5,bump=.15,scale=14,var=.45,vscale=2)
box((12,8,.35),(0,1,-1.5),desk)
w=mat('#8b4a20',.22,.55,bump=.18,scale=30,var=.45,vscale=7); gold=mat('#d2a037',.25,metal=1)
cyl(.85,.24,(-.15,0,-1.2),w,bev=.05); cyl(.62,.08,(-.15,0,-1.04),w,bev=.03)
g=link(bpy.data.objects.new('g',None)); g.location=(-.15,0,-.45); g.rotation_euler=(0,math.radians(-9),0)
parts=[cyl(.5,.95,(0,0,0),w,bev=.1), cyl(.53,.1,(0,0,.3),gold,bev=.03), cyl(.53,.1,(0,0,-.3),gold,bev=.03), cyl(.4,.1,(0,0,.52),w,bev=.04), cyl(.4,.1,(0,0,-.52),w,bev=.04),
       cyl(.13,2.5,(1.45,0,.0),w,rot=(0,math.pi/2,0),r2=.17,bev=.05), cyl(.21,.3,(2.65,0,0),w,rot=(0,math.pi/2,0),bev=.08)]
for o in parts: o.parent=g
g.rotation_euler=(0,math.radians(-34),0)
for i in range(170):
    a=random.random()*6.28; d=.75+random.random()**1.6*1.6; r=random.uniform(.015,.07)
    z=-1.05+random.random()**2*1.2
    tube([(-.15+d*math.cos(a),d*math.sin(a)*.6,z),(-.15+d*math.cos(a)+r*1.3*math.cos(a),d*math.sin(a)*.6,z+r*random.uniform(-1,1))],r*.35,w,taper=[1,.1])
paper=mat('#efe6d0',.85,bump=.3,scale=60)
for x,y,z,rz in ((-1.35,-.3,.6,.5),(-.9,.8,1.5,-.6),(1.25,.3,-.45,.3),(-1.5,.6,-.4,-.2),(.5,1.2,2.1,.8)):
    box((.5,.012,.65),(x,y,z),paper,rot=(random.uniform(-.6,.6),rz,random.uniform(-.5,.5)),bev=0)
spot((-3,-3,3.5),(0,0,-.7),900,'#ffe0b0',angle=40,blend=.6); spot((3,3,2),(0,0,0),900,'#ff6a3a',angle=45); area((0,-5,1),(0,0,0),50,'#ffffff',3)
render(cam_z=1.9,look_z=-.1,dof=.35)
