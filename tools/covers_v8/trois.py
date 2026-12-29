# Superman : trois nouvelles idées. python3 tools/covers_v8/trois.py -> trois.json
import os
ICI=os.path.dirname(os.path.abspath(__file__))
src=open(ICI+'/deux.py').read()
exec(compile(src.split("# A : la cape en plein ciel")[0],ICI+'/deux.py','exec'))

# A : la cabine téléphonique, la cape rouge qui en dépasse
def cabine(x,y):
    """cabine américaine vitrée, cadre métal, combiné visible, porte entrouverte d'où sort la cape"""
    alu,alus='#AEB8C8','#6E7A90'
    pan=P('M26 -100 Q42 -92 56 -96 Q70 -98 80 -88 Q66 -78 72 -62 Q78 -46 96 -38 Q76 -28 66 -40 Q56 -20 40 -28 Q36 -8 26 -4Z','#D71F26')+P('M26 -100 Q44 -68 40 -28 Q36 -8 26 -4Z','#A3101A')+P('M56 -96 Q70 -98 80 -88 Q66 -78 72 -62 Q78 -46 96 -38 Q76 -28 66 -40 Q62 -70 56 -96Z','#EF3B33')
    tel=S(R(-18,-92,18,30,'#1A1E28',2),C(-9,-72,5,'#AEB8C8'),R(-15,-88,12,5,'#3A4050',1),L('M-18 -86 q-8 2 -6 22 q2 18 14 12','#1A1E28',2),R(-26,-62,34,4,alus))
    return at(x,y,1.08,E(0,2,50,7,'#000',.45),glow(0,-78,80,'#FFE2A0',.6,ry=104),
      R(-30,-146,60,146,'#FFEFC0',0,.75),tel,
      *[R(a,-146,4,146,alu) for a in (-32,-3,28)],R(30,-146,4,146,alus),
      *[R(-32,b,66,3.5,alu) for b in (-112,-50,-24)],R(-30,-22,60,22,alus),R(-30,-22,60,3,alu),
      R(-37,-164,76,18,'#C9D2E0',3),R(12,-164,27,18,alu,3),texte2(0,-151,'PHONE',12,'#1A2440',2),R(-37,-2,76,6,'#3A4258',1),
      pan,R(30,-80,4,18,'#F2C14E',2))
surg('a','pt27',repl={35:cabine(98,228)},rm=(35,))

# B : la traînée rouge dans le ciel, toute la ville lève les yeux
trainee=S(P('M-20 196 Q60 150 112 112 Q134 94 156 70 L164 80 Q146 108 120 128 Q70 166 -20 236Z','#D71F26',.55),
  P('M10 184 Q80 136 118 108 Q138 92 156 70 L160 76 Q146 100 120 120 Q84 148 10 200Z','#EF3B33'),
  L('M30 168 Q96 126 154 72','#FFB09A',2.2),glow(160,72,30,'#FFE0C0',.95),C(160,72,7,'#FFF6E8'),C(158,74,4.5,'#FF5A46'))
surg('b','pt13',repl={146:S(trainee,skyline(214,'#2A1A55',21,None,30,74,16,30),skyline(216,'#140B30',5,'#FFC860',12,48,16,30))},rm=(146,22))

# C : le kiosque où s'empilent les illustrés, et le chèque de 130 $
def illustre(x,y,w,h,r,c):
    return at(x,y,1,G(f'rotate({r})',R(-w/2+2,-h+2,w,h,'#000',1.5,.35),R(-w/2,-h,w,h,'#F6EEDA',1.5),R(-w/2+3,-h+11,w-6,h-14,c,1),R(-w/2+4,-h+3,w-8,5,'#F2C14E',1),
      P(f'M{-w*.18} {-h*.68} Q0 {-h*.6} {w*.18} {-h*.68} Q{w*.2} {-h*.34} {w*.34} {-h*.14} Q{w*.14} {-h*.2} 0 {-h*.12} Q{-w*.14} {-h*.2} {-w*.34} {-h*.14} Q{-w*.2} {-h*.34} {-w*.18} {-h*.68}Z','#D71F26' if c!='#D71F26' else '#FFF0D0')))
rayon=S(*[illustre(x,134,21,30,0,c) for x,c in zip((62,86,110,134),('#2A5E94','#F2C14E','#2A5E94','#F2C14E'))])
devant=S(illustre(64,166,38,54,-9,'#2A5E94'),illustre(136,166,38,54,9,'#F2C14E'),illustre(100,166,50,72,0,'#2A5E94'))
cheque=at(100,240,1,G('rotate(-4)',R(-48,-19,100,42,'#000',2,.35),R(-52,-23,100,42,'#F6EEDA',2),R(-47,-18,90,32,'#E8DCBC',1),texte2(-2,6,'130 $',26,'#B8202A',1)))
h,ch=enfants(CV['pt24'])
surg('c','pt24',repl={28:rayon,56:devant+cheque},rm=set(range(29,36))|set(range(57,61)))

for k,s in list(W.items()):
    for n,i in enumerate(sorted(set(re.findall(r'\bid="([^"]+)"',s)),key=len,reverse=True)):
        s=re.sub(r'(id="|url\(#|href="#)'+re.escape(i)+r'(["\)])',lambda t:f'{t[1]}u{k}_{n}{t[2]}',s)
    W[k]=s
json.dump(W,open(ICI+'/trois.json','w'),ensure_ascii=False);print(list(W))
