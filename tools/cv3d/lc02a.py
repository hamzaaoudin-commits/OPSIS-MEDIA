from lib import *
# la cape seule au-dessus de la ville, l'étiquette du prix accrochée
sky([(0,'#f4a268'),(.3,'#c5536a'),(1,'#1a2350')],1,lo=-.15,hi=.35)
def cape():
    N,M=90,120; v=[];f=[]
    for j in range(M+1):
        t=j/M
        for i in range(N+1):
            u=i/N*2-1
            wid=.55+1.15*t**.8
            x=u*wid+.55*t*t-.25+.1*math.sin(t*5)*t
            fold=math.sin(u*8.5+t*2.2)*(.05+.2*t)+math.sin(u*17-t*5)*.05*t
            y=fold+.9*t*t
            z=2.05-t*2.75+.42*t**2*math.sin(u*3.2+1.4)+.12*math.cos(u*10+t*3)*t-.1*(1-u*u)*(1-t)
            v.append((x,y,z))
    for j in range(M):
        for i in range(N):
            a=j*(N+1)+i; f.append((a,a+1,a+N+2,a+N+1))
    o=mesh(v,f,mat('#c01822',.55,.3,bump=.25,scale=90,sheen=.6)); mod(o,'SOLIDIFY',thickness=.025); return o
o=cape()
gold=mat('#e0a83a',.3,metal=1)
for x in (-.82,.33): cyl(.11,.08,(x,-.05,2.0),gold,rot=(math.pi/2,0,0))
tube([(-.82,-.05,2.0),(-.25,-.12,1.86),(.33,-.05,2.0)],.02,gold)
# étiquette
card=mat('#f2e8cf',.7,bump=.2,scale=90); ink=mat('#1a1316',.6)
tube([(.33,-.1,1.98),(.85,-.55,1.6),(.78,-.8,.95)],.011,mat('#efe8d8',.7))
g=link(bpy.data.objects.new('tag',None)); g.location=(.72,-.85,.45); g.rotation_euler=(0,math.radians(13),math.radians(-8))
for o in (box((1.12,.05,.78),(0,0,0),card,bev=.03), text('130 $',.44,(0,-.05,-.04),ink), cyl(.055,.03,(0,-.03,.29),ink,rot=(math.pi/2,0,0)), box((.8,.01,.035),(0,-.035,-.29),mat('#b5202a',.6),bev=0)): o.parent=g
# ville
b=mat('#171a33',.8); win=mat('#ffd58a',emit='#ffc870',estr=2.5)
x=-4.5
while x<4.5:
    w=random.uniform(.45,.85); h=random.uniform(.5,1.9); y=random.uniform(5,8)
    box((w,.6,h+3),(x,y,-2.9+(h+3)/2-.6),b)
    for k in range(int(h*9)):
        if random.random()<.45: box((.07,.02,.09),(x+random.choice((-.15,0,.15))*w*1.6,y-.31,-.5+random.random()*(h-.3)-.6),win,bev=0)
    x+=w+.06
sun((-.7,.5,-.35),3.5,'#ffb27a',3); area((-2.5,-5,3),(0,0,.5),170,'#ffe6da',3); area((3.5,1.5,2),(0,0,.5),130,'#ff9a6a',1.5)
render(cam_z=.4,look_z=.15)
