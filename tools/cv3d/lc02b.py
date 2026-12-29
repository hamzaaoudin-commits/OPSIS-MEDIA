from lib import *
# le contrat signé sur la table à dessin, et la cape rouge qui en sort
sky([(0,'#06070c'),(1,'#10131f')])
wood=mat('#4a2c19',.4,.4,bump=.2,scale=18,var=.5,vscale=2.5)
box((12,9,.3),(0,1,-1.45),wood)
paper=mat('#e8ddc2',.85,bump=.3,scale=80); ink=mat('#1d1a22',.5); red=mat('#c01822',.55,.3,bump=.25,scale=90,sheen=.6)
box((2.3,2.6,.02),(-.1,-.9,-1.28),paper,rot=(0,0,math.radians(5)),bev=0)
text('130 $',.52,(-.12,-1.62,-1.262),ink,rot=(0,0,math.radians(5)),ext=.002)
for k in range(9):
    w=random.uniform(1.2,1.8); box((w,.035,.004),(-.1-(1.8-w)/2,.12-k*.14,-1.265),mat('#6c6458',.9),rot=(0,0,math.radians(5)),bev=0)
# la cape : un tissu qui jaillit du papier et s'envole
N,M=80,130; v=[];f=[]
for j in range(M+1):
    t=j/M
    for i in range(N+1):
        u=i/N*2-1
        wid=.06+1.35*math.sin(min(1,t*1.05)*math.pi/2)**1.6
        fold=math.sin(u*9+t*4)*(.03+.17*t)
        x=.1+u*wid*.95+.55*math.sin(t*3.0)-.1*t
        y=.1+fold+.55*t
        z=-1.24+2.85*t**.95+.3*t*t*math.sin(u*3+1)+.1*math.cos(u*11)*t
        v.append((x,y,z))
for j in range(M):
    for i in range(N):
        a=j*(N+1)+i; f.append((a,a+1,a+N+2,a+N+1))
mod(mesh(v,f,red),'SOLIDIFY',thickness=.022)
# plume et encrier
black=mat('#0c0b10',.15,.6); steel=mat('#b9b4a8',.25,metal=1)
cyl(.28,.34,(1.5,-.9,-1.13),black,r2=.23); cyl(.14,.12,(1.5,-.9,-.92),steel)
tube([(.5,-1.9,-1.22),(1.1,-1.75,-1.2),(1.75,-1.6,-1.19)],.04,black); tube([(.3,-1.95,-1.23),(.5,-1.9,-1.22)],.02,steel,taper=[.1,1])
# lampe
spot((-3.2,-2.2,3.4),(0,-.4,-.6),900,'#ffd9a0',angle=46,blend=.6)
spot((3.5,2.5,3),(0,.4,.6),700,'#6f8fff',angle=40)
area((0,-5,2),(0,0,0),30,'#ffffff',4)
render(cam_z=3.6,look_z=-.5,dof=.4,exposure=.4)
