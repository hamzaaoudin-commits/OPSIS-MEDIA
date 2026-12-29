from lib import *
# la chaise sous la lampe, et devant elle une paire neuve
sky([(0,'#06070a'),(1,'#141923')])
ground(-1.25, mat('#2b2b30',.55,.4,bump=.35,scale=9,var=.35,vscale=1.3))
box((14,.3,9),(0,3.4,2.6),mat('#232a33',.85,bump=.5,scale=5,var=.3,vscale=.6))
wood=mat('#3a2416',.45,.4,bump=.25,scale=25,var=.45,vscale=4); strap=mat('#150f0c',.5,.4,bump=.3,scale=60); brass=mat('#b08a4a',.35,metal=1)
cz=-1.25; y=.9
for x in (-.62,.62):
    box((.17,.17,1.3),(x,y-.5,cz+.65),wood); box((.17,.17,3.0),(x,y+.5,cz+1.5),wood)
    box((.2,1.25,.13),(x,y,cz+1.72),wood); box((.15,.15,.45),(x,y-.5,cz+1.5),wood)
    box((.24,.2,.16),(x,y-.33,cz+1.8),strap); box((.07,.02,.09),(x,y-.45,cz+1.8),brass)
box((1.42,1.15,.16),(0,y,cz+1.22),wood)
for z in (1.9,2.35,2.8): box((1.2,.09,.22),(0,y+.5,cz+z),wood)
box((1.3,.05,.17),(0,y+.42,cz+2.35),strap); box((.14,.05,.14),(0,y+.39,cz+2.35),brass)
white=mat('#d9d4c8',.6,bump=.4,scale=70); sole=mat('#efe9da',.5,bump=.15,scale=50); lace=mat('#f4efe2',.7); red=mat('#c0262c',.45,bump=.3,scale=60)
shoe((-.42,-.95,-1.25),(0,0,math.radians(-22)),red,sole,lace,.62,accent=white)
shoe((.55,-.45,-1.25),(0,0,math.radians(-38)),red,sole,lace,.62,accent=white)
spot((0,-1.6,6.0),(0,.8,0),2400,'#ffe2b0',angle=34,blend=.55)
area((-4,-4,1),(0,0,-.6),35,'#5c7fb8',3)
area((3.5,2.4,1.5),(0,.5,0),50,'#7d9fd8',1)
# lampe
cyl(.55,.4,(0,.2,3.55),mat('#14140f',.35,metal=1),r2=.16); cyl(.02,2.6,(0,.2,5),mat('#0a0a0a',.6))
cyl(.4,.03,(0,.2,3.34),mat('#fff2d0',emit='#ffe2b0',estr=6))
spot((-4,-4,3),(0,1,.8),520,"#ffd9a0",angle=22,blend=.8)
spot((3.2,2.6,3.5),(0,1,.6),600,"#8fb0ff",angle=30)
fog(.018)
area((-2.6,-3,1.6),(0,1,.6),90,"#ffdcae",1.6); area((0,2.9,1.2),(0,.9,.8),120,"#c06a3a",2.5)
render(cam_z=2.3,look_z=.35,exposure=.5)
