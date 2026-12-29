from lib import *
# deux chaussures face à face, chacune sur sa rive
sky([(0,'#0d0a14'),(1,'#1c1a2e')])
left=mat('#7d2430',.7,bump=.8,scale=14,var=.25,vscale=5); right=mat('#1f4763',.7,bump=.8,scale=14,var=.25,vscale=5)
def bank(sign,m):
    pts=[]
    for i in range(41):
        y=-7+i*.45; x=sign*(.3+.22*math.sin(y*1.15+.6)+.06*noise.noise(Vector((y*2.3,0,0))))
        pts.append((x,y))
    pts+=[(sign*9,11),(sign*9,-7)]
    n=len(pts); v=[(x,y,-.35) for x,y in pts]+[(x,y,-1.9) for x,y in pts]
    f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    mod(mesh(v,f,m,False),'BEVEL',width=.06,segments=3,limit_method='ANGLE')
bank(-1,left); bank(1,right)
# rivière entre les deux
ground(-1.2,mat('#0f2a33',.04,.9,bump=.12,scale=3))
white=mat('#eee9dc',.5,bump=.2,scale=60); sole=mat('#e7e1d2',.45,bump=.15,scale=50); dark=mat('#17131a',.5)
shoe((-1.12,-.25,-.35),(0,0,math.radians(-7)),mat('#c7252e',.4,bump=.3,scale=55),sole,white,.86,accent=dark)
shoe((1.12,-.25,-.35),(0,0,math.radians(187)),mat('#1c63a8',.4,bump=.3,scale=55),sole,white,.86,accent=dark)
# les deux usines, au loin
brick=mat('#241a20',.9); win=mat('#ffcf7a',emit='#ffb95c',estr=3)
for s in (-1,1):
    for i in range(3):
        x=s*(1.35+i*.72); box((.7,.7,.9),(x,7,.1),brick)
        mesh([(x-.35,6.65,.55),(x+.35,6.65,.55),(x+.35,6.65,.95)],[(0,1,2)],brick,False)
        for k in (-.17,.17): box((.16,.05,.18),(x+k,6.62,.18),win)
    cyl(.14,2.3,(s*2.9,7.4,.8),brick,r2=.1)
spot((-4.5,-3,4),(-1,0,0),900,'#ff8f72',angle=30); spot((4.5,-3,4),(1,0,0),900,'#6fc2ff',angle=30)
area((0,9,2.5),(0,0,-.5),500,'#ffb27a',3); area((0,-6,4),(0,0,0),60,'#ffffff',4)
render(cam_z=4.2,look_z=.2,dof=.4,exposure=.5)
