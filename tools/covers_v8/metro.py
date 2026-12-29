# Superman : grande cape au vent devant Metropolis (ville art déco), 2 lumières
import os
ICI=os.path.dirname(os.path.abspath(__file__))
exec(compile(open(ICI+'/five.py').read().split("# ------------------------------------------------------------ Let")[0],ICI+'/five.py','exec'))

def tour(x,w,h,c,lum,win,base=262,fleche=True,o=.9):
    """gratte-ciel art déco : retraits, couronne, flèche, fenêtres en bandes verticales"""
    y=base-h; s=''
    s+=R(x,y+h*.22,w,h*.78,c)+R(x+w*.12,y+h*.1,w*.76,h*.14,c)+R(x+w*.26,y,w*.48,h*.12,c)
    s+=P(f'M{x+w*.26} {y} L{x+w*.5} {y-w*.42} L{x+w*.74} {y}Z',c)
    if fleche: s+=L(f'M{x+w*.5} {y-w*.3} V{y-w*.42-h*.1}',c,1.4)
    s+=R(x+w*.62,y+h*.22,w*.38,h*.78,dk(c,.22))+R(x,y+h*.22,1.3,h*.78,lum,0,.8)+R(x+w*.12,y+h*.1,1,h*.12,lum,0,.8)+R(x+w*.26,y,1,h*.1,lum,0,.8)
    r=random.Random(int(x*7+w))
    for i in range(int((w-4)/4.5)):
        yy=y+h*.26
        while yy<base-4:
            ll=r.uniform(5,16)
            if r.random()<.45: s+=R(round(x+3+i*4.5,1),round(yy,1),1.8,round(min(ll,base-yy),1),win,0,o)
            yy+=ll+r.uniform(2,6)
    return s

def cape_g(x,y,s,r=0):
    """longue cape : encolure creuse avec deux pointes, tissu bien plus long que large, ondulation en S"""
    g1,u1=lin((0,'#FF4A38'),(.5,'#D8141F'),(1,'#8E0712'),v=(0,0,1,1))
    bord_g='M38 34 C18 62 22 96 12 122 C4 146 14 168 4 194'
    bas_='C30 176 44 180 56 204 C70 180 92 176 106 198 C116 168 140 160 164 176'
    bord_d='C160 152 166 134 196 116 C166 118 146 108 140 90 C132 64 112 46 90 30'
    contour=bord_g+' '+bas_+' '+bord_d+' C82 54 56 58 38 34Z'
    return at(x,y,s, g1,
        P(contour,u1),
        P('M46 48 C36 90 44 140 4 194 C30 176 44 180 56 204 C62 150 52 100 58 52Z','#7E0611'),
        P('M58 52 C52 100 62 150 56 204 C70 180 92 176 106 198 C86 150 90 98 68 52Z','#EE2B30'),
        P('M68 52 C90 98 86 150 106 198 C116 168 140 160 164 176 C118 140 116 90 76 48Z','#97091A'),
        P('M76 48 C116 90 118 140 164 176 C160 152 166 134 196 116 C150 118 130 78 82 42Z','#FF4C3C'),
        P('M82 42 C130 78 150 118 196 116 C166 118 146 108 140 90 C132 64 112 46 90 30Z','#C4121E'),
        L(bord_g,'#FF9A7E',2), L('M90 30 C112 46 132 64 140 90 C146 108 166 118 196 116','#FF9A7E',2),
        L('M58 52 C52 100 62 150 56 204 M76 48 C116 90 118 140 164 176','#FF8266',1.2,.6),
        # encolure creuse : ourlet, revers aux deux épaules, attaches dorées
        L('M38 34 C56 58 82 54 90 30','#FF7A60',2.4),
        P('M38 34 C30 30 28 42 30 56 C38 50 46 48 54 49 C48 46 42 40 38 34Z','#A90C18'),
        P('M90 30 C98 26 102 36 100 50 C92 44 84 42 74 46 C82 42 86 36 90 30Z','#A90C18'),
        L('M30 56 C38 50 46 48 54 49 M100 50 C92 44 84 42 74 46','#FF7A60',1.4),
        C(39,37,3.2,'#F2C45A'), C(89,33,3.2,'#F2C45A'), r=r)

etq=lambda x,y,r: at(x,y,1,G(f'rotate({r})',R(-30,-12,62,30,'#000',2,.35),R(-34,-16,62,30,'#F6EEDA',2),C(-26,-8,2.4,'#5A2A2A'),texte2(1,6,'130 $',18,'#B8202A',.5)))
def ville_(c1,c2,c3,lum,win,o2=.75):
    return S(*[tour(x,w,h,c1,lum,win,262,o=.35) for x,w,h in((-8,26,118),(30,22,148),(66,28,108),(108,24,156),(146,26,126),(176,28,140))],
             *[tour(x,w,h,c2,lum,win,268,o=o2) for x,w,h in((4,30,86),(46,26,112),(92,34,82),(136,28,104),(172,34,72))],
             *[tour(x,w,h,c3,lum,win,300,False,.6) for x,w,h in((-14,44,70),(32,36,54),(70,48,62),(122,40,50),(164,46,68))])
W={}
W['a']=cover('#3A2A6A','#120818',
    fill('M0 0H200V300H0Z',(0,'#2E2A72'),(.35,'#B8506A'),(.62,'#FF9A4E'),(1,'#FFD48A')),stars(16,50,4),
    C(100,128,78,'#FFE4A8',.85),glow(100,128,150,'#FFD080',.6),
    ville_('#8A3E66','#4A1E52','#1C0C30','#FFC48A','#FFE9A0'),
    cape_g(12,22,1.0,-6), etq(156,226,-8), bas(238))
W['b']=cover('#0A1238','#04030A',
    fill('M0 0H200V300H0Z',(0,'#060C2C'),(.55,'#22357A'),(1,'#4A6AB0')),stars(56,120,9),
    poly([(20,262),(0,0),(52,0)],'#BFD4FF',.13),poly([(180,262),(150,0),(200,0)],'#BFD4FF',.13),
    moon(100,96,60),
    ville_('#2A3A74','#151E4A','#080B22','#8AA8F0','#FFD870'),
    cape_g(12,22,1.0,-6), etq(156,226,-8), bas(238))
for k,s in list(W.items()):
    for n,i in enumerate(sorted(set(re.findall(r'\bid="([^"]+)"',s)),key=len,reverse=True)):
        s=re.sub(r'(id="|url\(#|href="#)'+re.escape(i)+r'(["\)])',lambda t:f'{t[1]}m{k}_{n}{t[2]}',s)
    W[k]=s
json.dump(W,open(ICI+'/metro.json','w'),ensure_ascii=False);print(list(W))
