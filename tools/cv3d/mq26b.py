from lib import *
# une seule chaussure, coupée en deux, les moitiés qui s'écartent
sky([(0,'#c3862f'),(1,'#e8b455')],1,lo=-.2,hi=.3)
ground(-1.3,mat('#a96c24',.7,bump=.3,scale=8))
white=mat('#f1ecdf',.5,bump=.2,scale=60); sole=mat('#efe9da',.45,bump=.15,scale=50); dark=mat('#17131a',.5)
def half(sign,col):
    r=shoe((sign*.3,0,-.05+sign*.16),(0,math.radians(sign*5),math.radians(-10)),mat(col,.4,bump=.3,scale=55),sole,white,1.5,accent=dark)
    for o in list(r.children):
        if o.type=='MESH':
            bm=bmesh.new(); bm.from_mesh(o.data)
            bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(1,0,0),clear_outer=sign<0,clear_inner=sign>0)
            bm.to_mesh(o.data); bm.free()
        else:
            pts=o.data.splines[0].bezier_points
            if (sum(p.co.x for p in pts)/len(pts)<0)!=(sign<0): o.hide_render=True
    # tranche : on voit la mousse et la doublure
    def face(pts,m):
        f=mesh(pts,[tuple(range(len(pts)))],m,False); f.parent=r
    face([(0,-.32,0),(0,.32,0),(0,.32,.24),(0,-.32,.24)],sole)
    face([(0,-.30,.22)]+[(0,-.30*math.copysign(abs(math.cos(math.pi*k/20))**.75,math.cos(math.pi*k/20)),.2+.5*math.sin(math.pi*k/20)**.8) for k in range(21)]+[(0,.30,.22)],mat('#e6d3b0',.9,bump=.6,scale=40))
half(-1,'#c7252e'); half(1,'#1c63a8')
# fil encore tendu entre les deux
tube([(-.3,-.35,.28),(0,-.35,.02),(.3,-.35,.45)],.012,white)
for i in range(70):
    r=random.uniform(.008,.035); box((r,r,r),(random.gauss(0,.14),random.gauss(-.2,.2),random.gauss(.15,.55)),white,rot=(random.random()*3,random.random()*3,0),bev=r*.3)
sun((.5,.6,-.6),3.2,'#fff0d8',6); area((-3,-5,2),(0,0,0),130,'#ffe9c8',3); area((4,-2,1),(0,0,0),60,'#ffffff',2)
render(cam_z=1.6,look_z=-.1)
