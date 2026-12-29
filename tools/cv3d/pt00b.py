from lib import *
# au petit matin, une chaussure de course qui décolle de la ligne de départ
sky([(0,'#1a0f1c'),(.42,'#e4573a'),(.55,'#f6a45a'),(1,'#27305c')],.9,lo=-.12,hi=.32)
ground(-1.3, mat('#8e2f22',.85,bump=1,scale=28,var=.35,vscale=9))
white=mat('#e9e4d8',.6,bump=.3,scale=60)
box((14,.22,.02),(0,-.1,-1.29),white)
for x in (-2.4,-.8,.8,2.4): box((.08,30,.02),(x,8,-1.29),white,bev=0)
red=mat('#d3232c',.38,.45,bump=.3,scale=55); sole=mat('#efe9da',.45,bump=.15,scale=50); dark=mat('#141014',.5)
shoe((.05,0,.0),(0,math.radians(-27),math.radians(-14)),red,sole,white,1.55,accent=dark)
# éclats de piste soulevés
m=mat('#b5452f',.9)
for i in range(420):
    t=random.random()**1.6
    x=-.9-t*1.5+random.gauss(0,.22); z=-1.25+random.random()**2*(1.1*(1-t)+.15); r=random.uniform(.008,.05)*(1-t*.5)
    box((r,r,r),(x,random.gauss(0,.35),z),m,rot=(random.random()*3,random.random()*3,random.random()*3),bev=r*.3)
sun((.75,-.25,-.35),4.5,'#ffb066',4)
area((-3,-5,3),(0,0,0),120,'#c9b3ff',3)
spot((-4,3,2.5),(0,0,.3),700,'#ff7a45',angle=40)
render(cam_z=1.1,look_z=.1,dof=.35)
