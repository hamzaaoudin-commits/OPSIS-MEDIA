import bpy,bmesh,math,random,sys
import numpy as np
from mathutils import Vector
V=sys.argv[sys.argv.index('--')+1]; K=int(V); V='B'; RES=int(sys.argv[sys.argv.index('--')+2]); SPP=int(sys.argv[sys.argv.index('--')+3]); out=sys.argv[sys.argv.index('--')+4]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mat(name,col,rough,spec=.5,bump=0,scale=200,coat=0,sheen=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12;b.inputs['Sheen Weight'].default_value=sheen
    if bump:
        tc=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=6;n.inputs['Roughness'].default_value=.65
        bm=nt.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=bump;bm.inputs['Distance'].default_value=.02
        nt.links.new(tc.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs['Fac'],bm.inputs['Height']);nt.links.new(bm.outputs['Normal'],b.inputs['Normal'])
    return m
PAPER=mat('paper',(.004,.0038,.0036),.55,.28,bump=.3,scale=55)
PAPER2=mat('paper2',(.0055,.0052,.005),.5,.3,bump=.3,scale=60)
WAX=mat('wax',(.006,.005,.0048),.24,.55,bump=.18,scale=7,coat=.35)
TWINE=mat('twine',(.022,.019,.017),.75,.3,bump=.8,scale=60,sheen=.3)
def obj(name,verts,faces,m,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return o
def slab(name,pts,z0,th,m,bev=.008,sub=0):
    bm=bmesh.new();vs=[bm.verts.new((x,y,z0)) for x,y in pts];f=bm.faces.new(vs)
    r=bmesh.ops.extrude_face_region(bm,geom=[f])
    for v in [e for e in r['geom'] if isinstance(e,bmesh.types.BMVert)]: v.co.z+=th
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);me.materials.append(m)
    md=o.modifiers.new('b','BEVEL');md.width=bev;md.segments=3;md.limit_method='ANGLE'
    return o
random.seed(4)
def deckle(pts,step=.05,amp=.008):
    out=[]
    for i in range(len(pts)):
        a=Vector(pts[i]);b=Vector(pts[(i+1)%len(pts)]);n=max(1,int((b-a).length/step));d=(b-a).normalized();nr=Vector((-d.y,d.x))
        for k in range(n):
            p=a.lerp(b,k/n)+(nr*random.uniform(-amp,amp) if k else Vector((0,0)));out.append((p.x,p.y))
    return out
# ---------- cachet : relief calculé ----------
def seg(px,py,a,b):
    ax,ay=a;bx,by=b;dx,dy=bx-ax,by-ay;t=np.clip(((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy),0,1);return np.hypot(px-ax-t*dx,py-ay-t*dy)
def smooth(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def seal(cx,cy,z,R):
    N=520
    g=np.linspace(-1.3,1.3,N);x,y=np.meshgrid(g,g)
    q=np.hypot(x,y);a=np.arctan2(y,x)%(2*math.pi)
    def bumpa(c,w): return np.exp(-((np.angle(np.exp(1j*(a-c))))/w)**2)
    out=1+.05*np.sin(3*a+1)+.035*np.sin(7*a+2.4)+.018*np.sin(13*a)+.17*bumpa(5.3,.16)+.11*bumpa(2.1,.22)+.07*bumpa(.5,.12)
    r=np.where(q<.6,q,q/(1+(out-1)*smooth(.6,1,q)))
    edge=np.sqrt(np.clip(1-((r-.82)/.18)**2,0,1))
    h=np.where(r>.82,.17*edge,.17)
    h+= .05*np.exp(-((q-.80)/.07)**2)*(1+.35*np.sin(4*a+.7)+.2*np.sin(9*a))
    h-= .075*(1-smooth(.64,.70,q))
    base=h.copy()
    def add(mask_d,w,ht): 
        nonlocal h
        h=np.maximum(h,base+ht*np.sqrt(np.clip(1-(mask_d/w)**2,0,1)))
    add(np.abs(q-.665),.022,.035)
    for i in range(56):
        t=2*math.pi*i/56;add(np.hypot(x-.595*np.cos(t),y-.595*np.sin(t)),.02,.028)
    # étoile à quatre branches
    u=np.abs(x);v=np.abs(y)
    star=(u/.37)**.72+(v/.44)**.72
    h=np.maximum(h,base+.11*np.clip((1-star)*2.2,0,1)**.6)
    # laurier
    for side in (1,-1):
        for i in range(5):
            t=math.radians(-90+side*(24+i*29))
            px,py=.47*math.cos(t),.47*math.sin(t);tg=t+side*math.pi/2
            for off,ln,wd in ((-side*.55,.21,.062),(side*.5,.16,.05)):
                d=tg+off;ex,ey=px+ln*math.cos(d),py+ln*math.sin(d);mx,my=(px+ex)/2,(py+ey)/2
                lu=(x-mx)*math.cos(d)+(y-my)*math.sin(d);lv=-(x-mx)*math.sin(d)+(y-my)*math.cos(d)
                e=(lu/(ln/2))**2+(lv/wd)**2
                h=np.maximum(h,base+.068*np.sqrt(np.clip(1-e,0,1)))
    add(np.hypot(x,y+.47),.035,.045)
    # fêlures : deux lignes brisées
    c1=np.interp(y,[-1.4,-.8,-.45,-.1,.2,.55,.9,1.4],[.2,.02,.16,-.08,.07,-.12,.03,-.1])
    c2=np.interp(x,[-1.4,-.1,.2,.45,.7,1.0,1.4],[-.1,.02,-.12,.06,-.08,.1,.02])
    d1=np.abs(x-c1);d2=np.where(x>c1,np.abs(y-c2),9.0)
    inside=r<=1
    if K==1:
        h=h-.11*np.exp(-(d1/.022)**2)-.09*np.exp(-(d2/.02)**2)
    parts=[(inside,0,0,0,0)]
    if K>=2:
        sp=1.0 if K==2 else 3.2
        parts=[(inside&(x<c1),-.11*sp,-.03*sp,6*sp,.02),(inside&(x>=c1)&(y>=c2),.10*sp,.07*sp,-7*sp,.05),(inside&(x>=c1)&(y<c2),.08*sp,-.11*sp,9*sp,0)]
    H=np.maximum(h,.01)
    for n,(mask,dx,dy,ang,lift) in enumerate(parts):
        cm=mask[:-1,:-1]&mask[1:,:-1]&mask[:-1,1:]&mask[1:,1:]
        idx=-np.ones((N,N),int);verts=[];faces=[]
        mx=float(x[mask].mean());my=float(y[mask].mean());ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang))
        def pos(i,j,top):
            px=x[i,j]-mx;py=y[i,j]-my
            return (cx+R*(mx+dx+px*ca-py*sa),cy+R*(my+dy+px*sa+py*ca),z+R*((H[i,j] if top else 0)+lift))
        base_id={}
        def vid(i,j,top):
            key=(i,j,top)
            if key not in base_id: base_id[key]=len(verts);verts.append(pos(i,j,top))
            return base_id[key]
        M=N-1
        for i,j in zip(*np.nonzero(cm)):
            faces.append((vid(i,j,1),vid(i,j+1,1),vid(i+1,j+1,1),vid(i+1,j,1)))
            for di,dj,e0,e1 in ((-1,0,(0,0),(0,1)),(0,1,(0,1),(1,1)),(1,0,(1,1),(1,0)),(0,-1,(1,0),(0,0))):
                ni,nj=i+di,j+dj
                if ni<0 or nj<0 or ni>=M or nj>=M or not cm[ni,nj]:
                    p=(i+e0[0],j+e0[1]);t=(i+e1[0],j+e1[1])
                    faces.append((vid(*t,1),vid(*p,1),vid(*p,0),vid(*t,0)))
        obj('seal%d'%n,verts,faces,WAX)
def strand(pts,rad,m,twist=True):
    # ficelle : deux brins torsadés
    P=[]
    for i in range(len(pts)-1):
        p0=Vector(pts[max(i-1,0)]);p1=Vector(pts[i]);p2=Vector(pts[i+1]);p3=Vector(pts[min(i+2,len(pts)-1)])
        n=max(8,int((p2-p1).length*160))
        for k in range(n):
            t=k/n;t2=t*t;t3=t2*t
            P.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t2+(-p0+3*p1-3*p2+p3)*t3))
    P.append(Vector(pts[-1]))
    for ph in (0,math.pi):
        cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=rad*.62;cu.bevel_resolution=4;sp=cu.splines.new('POLY');sp.points.add(len(P)-1);L=0
        for i,p in enumerate(P):
            if i: L+=(p-P[i-1]).length
            d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();s=d.cross(Vector((0,0,1))).normalized();u=s.cross(d)
            q=p+(s*math.cos(L*34+ph)+u*math.sin(L*34+ph))*rad*.5
            sp.points[i].co=(*q,1)
        o=bpy.data.objects.new('t',cu);sc.collection.objects.link(o);cu.materials.append(m)
def rect(w,h): return [(-w,-h),(w,-h),(w,h),(-w,h)]
def envelope(w,h,flapy,z=0):
    slab('body',deckle(rect(w,h),amp=.0035),z,.07,PAPER,.012)
    slab('lf',deckle([(-w,-h),(.02,-.02),(-w,h)],amp=.002),z+.07,.022,PAPER2,.007)
    slab('rf',deckle([(w,-h),(w,h),(-.02,-.02)],amp=.002),z+.07,.022,PAPER2,.007)
    slab('bf',deckle([(-w,-h),(w,-h),(.12,.06),(0,.12),(-.12,.06)],amp=.002),z+.086,.016,PAPER,.006)
    slab('top',deckle([(-w,h),(-.16,flapy+.07),(-.05,flapy),(.05,flapy),(.16,flapy+.07),(w,h)],amp=.003),z+.108,.02,PAPER2,.008)
group=[]
if V=='A':
    envelope(1.28,.92,-.14)
    seal(0,-.14,.128,.5)
elif V=='B':
    envelope(1.12,1.55,.02)
    z=.165
    if K<2:
        strand([(-1.25,-.06,-.02),(-1.12,-.05,z-.02),(-.6,0,z),(0,.03,z),(.6,.02,z),(1.12,-.02,z-.02),(1.25,-.03,-.02)],.026,TWINE)
        strand([(.02,-1.68,-.02),(.02,-1.55,z-.02),(-.01,-.8,z),(0,0,z+.02),(.02,.8,z),(0,1.55,z-.02),(0,1.68,-.02)],.026,TWINE)
        strand([(-.2,-.3,.19),(-.34,-.62,.18),(-.3,-.9,.16),(-.46,-1.18,.15)],.022,TWINE)
        strand([(.2,-.3,.19),(.3,-.66,.18),(.48,-.86,.16),(.5,-1.14,.15)],.022,TWINE)
    else:
        lo=.0 if K==2 else 1
        strand([(-1.3,-.5-.3*lo,-.01),(-.95,-.62-.3*lo,z),(-.55,-.45-.35*lo,z),(-.3,-.75-.35*lo,z),(-.62,-1.02-.3*lo,z),(-.2,-1.25-.25*lo,z)],.026,TWINE)
        strand([(1.28,-.3-.6*lo,-.01),(.98,-.45-.55*lo,z),(.62,-.7-.45*lo,z),(.8,-1.05-.3*lo,z),(.38,-1.2-.3*lo,z),(.55,-1.6,-.01)],.026,TWINE)
    if K==3:
        top=bpy.data.objects['top']
        th=math.radians(68)
        me=top.data
        me.materials[0]=mat('flapin',(.03,.027,.025),.5,.4,bump=.3,scale=55)
        for v in me.vertices:
            u=1.55-v.co.y; t=v.co.z-.11
            v.co.y=1.53-u*math.cos(th)
            v.co.z=.07+u*math.sin(th)+t*math.cos(th)
        slab('card',deckle([(-.92,-.2),(.92,-.2),(.92,1.42),(-.92,1.42)],amp=.006),.135,.03,mat('card',(.022,.02,.019),.55,.3,bump=.25,scale=60),.006)
        seal(0,-.42,.15,.5)
    else:
        seal(0,.02,.15,.54)
else:
    # lettre pliée en trois, rubans pris sous la cire
    slab('b',deckle(rect(1.15,1.5),amp=.012),0,.05,PAPER,.008)
    slab('t',deckle([(-1.15,1.5),(-1.15,-.12),(1.15,-.02),(1.15,1.5)],amp=.012),.055,.035,PAPER2,.008)
    slab('u',deckle([(-1.15,-1.5),(1.15,-1.5),(1.15,.02),(-1.15,-.08)],amp=.012),.095,.035,PAPER,.008)
    for sx,lx in ((-1,-.62),(1,.62)):
        slab('r%d'%sx,[(sx*.04,-.05),(sx*.34,-.02),(lx+sx*.2,-1.82),(lx+sx*.03,-1.66),(lx-sx*.14,-1.9)],.135,.016,mat('rb%d'%sx,(.01,.009,.008),.32,.5,bump=.3,scale=90,sheen=.5),.004)
    seal(0,-.03,.155,.6)
# sol : reçoit seulement l'ombre
fl=obj('floor',[(-12,-12,-.022),(12,-12,-.022),(12,12,-.022),(-12,12,-.022)],[(0,1,2,3)],mat('f',(.45,.2,.12),.9,0),False);fl.is_shadow_catcher=True
rot={'A':-7,'B':4,'C':-4}[V]
for o in sc.collection.objects:
    if o.name!='floor':
        o.rotation_euler.z=math.radians(rot)
cam=bpy.data.cameras.new('c');cam.lens=103;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
tilt=math.radians(24);D=10.6;co.location=(0,-D*math.sin(tilt),D*math.cos(tilt));co.rotation_euler=(tilt,0,0)
def area(loc,e,size,col):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc
    o.rotation_euler=(Vector((0,0,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-3.2,2.4,2.4),250,1.2,(1,.93,.84))
area((3.6,.6,1.6),120,2.6,(.82,.88,1))
area((.6,3.6,1.4),150,1.2,(1,.9,.8))
area((-1,-2.5,4.5),45,4,(1,1,1))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.5,.47,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
sc.render.engine='CYCLES';sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.render.film_transparent=True
sc.view_settings.view_transform='Standard'
sc.render.resolution_x=RES;sc.render.resolution_y=int(RES*410/340);sc.render.filepath=out;sc.render.image_settings.color_mode='RGBA'
bpy.ops.render.render(write_still=True)
