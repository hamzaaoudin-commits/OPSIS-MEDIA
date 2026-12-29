# Adidas et Puma : propositions au niveau des affiches maison. python3 tools/covers_v8/adidas.py -> adidas.json
exec(compile(open(__file__.replace('adidas.py','five.py')).read().split('# ------------------------------------------------------------ Let')[0],'five','exec'))
import colorsys

def crampon(x, y, k=1):
    return at(x, y, k, P('M-6 0 H6 L4 10 H-4Z', '#3A2A1E'), P('M1 0 H6 L4 10 H1Z', '#1E140E'), P('M-4 8 H4 V11 H-4Z', '#D9DCE4'))

def botte(x, y, s, c, mx=1, r=0):
    """chaussure de football des années 1950, pointe à droite, semelle à y=0, longueur 120"""
    d, u = lin((0, lt(c, .28)), (.45, c), (1, dk(c, .45)))
    tige = ('M-56 -10 Q-62 -34 -54 -58 L-50 -74 Q-36 -82 -20 -72 Q-16 -54 -2 -46 Q14 -36 36 -33 Q62 -28 64 -16 Q65 -10 58 -9 Z')
    return at(x, y, s,
        *[crampon(px, 0) for px in (-44, -24, 22, 42)],
        P('M-57 -11 H62 Q66 -5 60 0 H-52 Q-59 -2 -57 -11Z', '#6A4224'), L('M-55 -6 H62', '#D9A86A', 1.2), L('M-52 0 H60', '#2A180C', 2),
        d, P(tige, u),
        P('M-56 -10 Q-62 -34 -54 -58 L-50 -74 Q-46 -76 -42 -76 Q-48 -46 -38 -26 Q-30 -14 -14 -9Z', dk(c, .28)),
        P('M36 -33 Q62 -28 64 -16 Q65 -10 58 -9 H30 Q26 -22 36 -33Z', dk(c, .18)), L('M36 -33 Q26 -22 30 -9', '#FFF3D8', 1, .7, x='stroke-dasharray="3 2.400"'),
        P('M-20 -72 Q-16 -54 -2 -46 L-8 -40 Q-26 -50 -28 -74Z', lt(c, .12)),
        P('M-50 -74 Q-36 -82 -20 -72 L-22 -68 Q-36 -74 -49 -69Z', '#F4E9D0'), P('M-47 -72 Q-36 -77 -23 -70 Q-34 -68 -47 -68Z', '#1A0C10'),
        P('M-30 -72 Q-26 -92 -14 -86 Q-12 -70 -6 -54 L-18 -56Z', lt(c, .2)),
        *[S(L(f'M{a} {b} L{a+13} {b+4}', '#FFF6E4', 3.2), L(f'M{a+12} {b-3} L{a+1} {b+9}', '#FFF6E4', 3.2), C(a, b, 1.6, '#1A0C10'), C(a + 13, b + 4, 1.6, '#1A0C10')) for a, b in ((-24, -66), (-18, -55), (-8, -48), (4, -43))],
        L('M-20 -66 q-18 -16 -22 -2 q4 10 22 2 q2 -20 16 -16 q4 10 -16 16 M-20 -66 q-14 8 -18 20', '#FFF6E4', 2.4),
        L('M-52 -54 Q-56 -30 -50 -14 M-48 -22 Q-10 -16 56 -17', '#FFF3D8', 1, .65, x='stroke-dasharray="3 2.400"'),
        L('M-52 -62 Q-60 -36 -54 -16 M2 -42 Q24 -33 44 -30', '#FFFFFF', 2.2, .4), mx=mx, r=r)

def ciel(halo_, cx=100, cy=112, r=98):
    d, u = lin((0, '#4E64A2'), (.55, '#C8707A'), (1, '#FFC488'))
    return S(stars(26, 90, 7, y0=8), d, C(cx, cy, r, u), glow(cx, cy + 40, 90, halo_, .55))

FOND = ('#4E64A2', '#06050B')
usines = S(usine(6, 170, 1, '#3A1E3E', '#FF7A62'), usine(194, 170, -1, '#1E2450', '#7ACBFF'))

# A : les deux chaussures face à face, la rivière les sépare
W['a'] = cover(*FOND,
    ciel('#FFE0A0'), usines,
    fill('M0 168H200V302H0Z', (0, '#4A2A48'), (1, '#0A0610')), paves(170, '#4A3050'),
    fill('M88 168 H112 Q104 190 126 214 Q146 244 130 302 H70 Q54 244 74 214 Q96 190 88 168Z', (0, '#FFC488'), (.3, '#C8707A'), (.7, '#4E64A2'), (1, '#141C3A')),
    L('M92 178 h16 M84 200 h24 M90 226 h30 M76 252 h34 M92 278 h30', '#FFE9C0', 1.8, .75),
    L('M88 168 Q96 190 74 214 Q54 244 70 302 M112 168 Q104 190 126 214 Q146 244 130 302', '#FFD9A8', 1.6, .8),
    E(46, 212, 46, 7, '#000', .55), E(154, 212, 46, 7, '#000', .55),
    botte(47, 200, .76, '#C62A30'), botte(153, 200, .76, '#2266B4', mx=-1),
    tetes(250, '#1A0E1E', '#FF9A7A', n=6, s=.95))

# B : une seule chaussure coupée en deux
def demi(cote, dx, c):
    clipd = f'M{-80 if cote<0 else 3} -130 H{-3 if cote<0 else 80} V30 H{-80 if cote<0 else 3}Z'
    return at(100 + dx, 178, 1.3, clip(clipd, botte(0, 0, 1, c)))
W['b'] = cover(*FOND,
    ciel('#FFF0C0', 100, 116, 94),
    poly([(92, 0), (108, 0), (132, 206), (68, 206)], '#FFF4D0', .3),
    fill('M0 196H200V302H0Z', (0, '#5A2E3A'), (1, '#0C0610')), carrel(198, '#4A2638', '#2E1628'),
    E(100, 206, 92, 9, '#000', .5),
    demi(-1, -11, '#C62A30'), demi(1, 11, '#2266B4'),
    L('M97 72 L104 98 L95 122 L106 146 L98 186', '#FFF6DC', 2.6), glow(100, 130, 30, '#FFF6DC', .7, ry=74),
    poudre(36, '#FFE9B8', seed=4, y0=60, y1=196, x0=78, x1=124, rm=1.8),
    tetes(248, '#2A1024', '#FF9A7A', n=6, s=.95))

# C : la finale de 1954, une chaussure géante sur la pelouse
W['c'] = cover(*FOND,
    ciel('#FFE9B0', 100, 108, 96),
    *[S(R(x - 1, 46, 2, 92, '#141830'), R(x - 13, 34, 26, 15, '#141830', 2), *[C(x - 8 + i * 8, 39 + j * 5.5, 2.2, '#FFF8DC') for i in range(3) for j in range(2)], glow(x, 41, 30, '#FFF4C8', .9)) for x in (22, 178)],
    P('M0 140 Q100 118 200 140 V180 H0Z', '#22285A'),
    *[C(3 + i * 7.4 + (j % 2) * 3.4, 141 + j * 8 - 9 * math.sin((3 + i * 7.4) / 200 * math.pi), 2.3, random.Random(i * 31 + j).choice(['#FFC488', '#C62A30', '#2266B4', '#8A90C8', '#5A64A0'])) for i in range(27) for j in range(4)],
    fill('M0 172H200V302H0Z', (0, '#2E8A54'), (1, '#06180E')),
    poursuite(100, 214, 60, '#FFF6DC', .2), E(100, 214, 72, 10, '#000', .5),
    botte(96, 200, 1.22, '#2A2230', r=-7), ballonf(172, 212, 1.3),
    herbe(214, '#3AA060', 3, 70, .9), herbe(244, '#1A5A34', 7, 90, 1.3),
    poudre(30, '#FFFFFF', seed=12, y0=20, y1=130, rm=1.8))

for k, s in list(W.items()):
    for n, i in enumerate(sorted({i for i in re.findall(r'\bid="([^"]+)"', s)})):
        s = re.sub(r'(id="|url\(#|href="#)' + re.escape(i) + r'(["\)])', lambda t: f'{t[1]}ad{k}_{n}{t[2]}', s)
    W[k] = s.replace('\n', '')
json.dump(W, open(ICI + '/adidas.json', 'w'), ensure_ascii=False); print(list(W))
