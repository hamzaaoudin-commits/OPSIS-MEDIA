from lib import *
def curtain(x,w,c,d,side): 
    n=5;return ''.join(P(f'M{x+i*w/n:.1f} 0 H{x+(i+1)*w/n+1:.1f} Q{x+(i+.6)*w/n:.1f} 120 {x+(i+1)*w/n+side*4:.1f} 230 H{x+i*w/n+side*4:.1f} Q{x+(i-.3)*w/n:.1f} 120 {x+i*w/n:.1f} 0Z',c if i%2 else d) for i in range(n))
def beam(x,y,x0,x1,y1,c,a=.4):
    d,u=lin((0,c,a),(1,c,a*.15));return d+P(f'M{x-5} {y} H{x+5} L{x1} {y1} H{x0}Z',u)
def crowd(y,c,seed=3,n=26,r=6.5,up=0):
    q=random.Random(seed);s=''
    for i in range(n):
        x=-4+i*208/n+q.uniform(-2,2);z=y+q.uniform(-5,5);s+=C(round(x),round(z),r,c)+P(f'M{x-r*1.6:.0f} {z+r*3:.0f} Q{x-r*1.5:.0f} {z+r:.0f} {x:.0f} {z+r*.9:.0f} Q{x+r*1.5:.0f} {z+r:.0f} {x+r*1.6:.0f} {z+r*3:.0f}Z',c)
        if q.random()<up: s+=L(f'M{x:.0f} {z+8:.0f} L{x+q.choice([-6,6]):.0f} {z-14:.0f}',c,3.4)
    return s+R(-5,y+8,210,300-y,c)
mic=lambda c,d:P('M-7 -26 Q-7 -36 0 -36 Q7 -36 7 -26 V-16 H-7Z',c)+L('M-7 -28 H7 M-7 -23 H7 M-3 -35 V-17 M3 -35 V-17',d,1)+R(-7.5,-17,15,3,d)+P('M-5 -14 H5 L3.500 0 H-3.500Z',d)
