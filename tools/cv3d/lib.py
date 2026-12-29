"""Briques communes des couvertures 3D (Blender, module bpy). Cadre : 4 x 6 unités au plan y=0.
Usage : python3 <scene>.py <largeur> <echantillons> <sortie.png>"""
import bpy, bmesh, math, random, sys
from mathutils import Vector, noise

W, SPP, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
random.seed(7)


def lin(h):
    """couleur #rrggbb -> linéaire"""
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in v)


def mat(col, rough=.6, spec=.3, bump=0, scale=30, metal=0, coat=0, emit=None, estr=1, sheen=0, var=0, vscale=3):
    m = bpy.data.materials.new('m'); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    c = lin(col) if isinstance(col, str) else col
    b.inputs['Base Color'].default_value = (*c, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = spec
    b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Sheen Weight'].default_value = sheen
    if emit:
        b.inputs['Emission Color'].default_value = (*lin(emit), 1)
        b.inputs['Emission Strength'].default_value = estr
    tc = nt.nodes.new('ShaderNodeTexCoord')
    if var:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = vscale; n.inputs['Detail'].default_value = 8
        r = nt.nodes.new('ShaderNodeValToRGB')
        r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .7
        r.color_ramp.elements[0].color = (*[x * (1 - var) for x in c], 1)
        r.color_ramp.elements[1].color = (*[min(1, x * (1 + var)) for x in c], 1)
        nt.links.new(tc.outputs['Object'], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], r.inputs['Fac'])
        nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 7
        bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = bump; bm.inputs['Distance'].default_value = .05
        nt.links.new(tc.outputs['Object'], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], bm.inputs['Height'])
        nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    return m


def link(o):
    sc.collection.objects.link(o); return o


def mesh(verts, faces, m, smooth=True, name='o'):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    return link(bpy.data.objects.new(name, me))


def mod(o, kind, **kw):
    md = o.modifiers.new(kind, kind)
    for k, v in kw.items(): setattr(md, k, v)
    return o


def box(size, loc, m, rot=(0, 0, 0), bev=.02):
    x, y, z = [s / 2 for s in size]
    v = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = mesh(v, f, m, False); o.location = loc; o.rotation_euler = rot
    if bev: mod(o, 'BEVEL', width=bev, segments=3)
    return o


def cyl(r, h, loc, m, rot=(0, 0, 0), n=48, r2=None, bev=.01):
    r2 = r if r2 is None else r2
    v = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), -h / 2) for i in range(n)]
    v += [(r2 * math.cos(2 * math.pi * i / n), r2 * math.sin(2 * math.pi * i / n), h / 2) for i in range(n)]
    f = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    f += [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    o = mesh(v, f, m, False); o.location = loc; o.rotation_euler = rot
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    if bev: mod(o, 'BEVEL', width=bev, segments=3, limit_method='ANGLE')
    return o


def tube(pts, r, m, taper=None):
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4
    cu.use_fill_caps = True
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        bp = s.bezier_points[i]; bp.co = p; bp.handle_left_type = bp.handle_right_type = 'AUTO'
        if taper: bp.radius = taper[i]
    cu.materials.append(m)
    return link(bpy.data.objects.new('c', cu))


def text(s, size, loc, m, rot=(math.pi / 2, 0, 0), ext=.01,
         font='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'):
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = s; cu.size = size; cu.extrude = ext
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.font = bpy.data.fonts.load(font)
    cu.materials.append(m)
    o = link(bpy.data.objects.new('t', cu)); o.location = loc; o.rotation_euler = rot
    return o


def ground(z, m, size=40, sub=200, amp=0, fr=.6, fine=0):
    v, f = [], []
    for j in range(sub + 1):
        for i in range(sub + 1):
            # maillage plus serré près de la scène
            u, w = i / sub * 2 - 1, j / sub * 2 - 1
            x, y = size / 2 * u * abs(u), size / 2 * w * abs(w)
            h = amp * noise.fractal(Vector((x * fr, y * fr, 0)), 1, 2, 4) if amp else 0
            if fine: h += fine * noise.fractal(Vector((x * 6, y * 6, 3)), 1, 2, 3)
            v.append((x, y, z + h))
    for j in range(sub):
        for i in range(sub):
            a = j * (sub + 1) + i
            f.append((a, a + 1, a + sub + 2, a + sub + 1))
    return mesh(v, f, m)


def sky(stops, strength=1.0, lo=-.25, hi=.45):
    """fond en dégradé vertical ; stops = [(position 0..1, couleur)]"""
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes['Background']
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = lo; mr.inputs['From Max'].default_value = hi
    r = nt.nodes.new('ShaderNodeValToRGB'); els = r.color_ramp.elements
    els[0].position, els[1].position = stops[0][0], stops[-1][0]
    els[0].color, els[1].color = (*lin(stops[0][1]), 1), (*lin(stops[-1][1]), 1)
    for p, c in stops[1:-1]:
        e = els.new(p); e.color = (*lin(c), 1)
    nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], mr.inputs['Value'])
    nt.links.new(mr.outputs['Result'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = strength


def aim(o, to):
    o.rotation_euler = (Vector(to) - o.location).to_track_quat('-Z', 'Y').to_euler()


def area(loc, to, power, col='#ffffff', size=2):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = power; l.color = lin(col); l.size = size
    o = link(bpy.data.objects.new('a', l)); o.location = loc; aim(o, to); return o


def spot(loc, to, power, col='#ffffff', angle=30, blend=.6, radius=.15):
    l = bpy.data.lights.new('s', 'SPOT'); l.energy = power; l.color = lin(col)
    l.spot_size = math.radians(angle); l.spot_blend = blend; l.shadow_soft_size = radius
    o = link(bpy.data.objects.new('s', l)); o.location = loc; aim(o, to); return o


def sun(to_dir, strength, col='#ffffff', angle=2):
    l = bpy.data.lights.new('u', 'SUN'); l.energy = strength; l.color = lin(col); l.angle = math.radians(angle)
    o = link(bpy.data.objects.new('u', l)); o.location = (0, 0, 8); o.rotation_euler = Vector(to_dir).to_track_quat('-Z', 'Y').to_euler(); return o


def fog(density, col='#ffffff', size=(30, 30, 14), loc=(0, 4, 2)):
    o = box(size, loc, bpy.data.materials.new('fog'), bev=0)
    m = o.data.materials[0]; m.use_nodes = True; nt = m.node_tree
    nt.nodes.remove(nt.nodes['Principled BSDF'])
    v = nt.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = density
    v.inputs['Color'].default_value = (*lin(col), 1); v.inputs['Anisotropy'].default_value = .4
    nt.links.new(v.outputs['Volume'], nt.nodes['Material Output'].inputs['Volume'])


def render(cam_z=2.0, look_z=0.0, dist=16.0, lens_h=6.0, exposure=0.0, dof=None):
    cam = bpy.data.cameras.new('c'); o = link(bpy.data.objects.new('c', cam)); sc.camera = o
    o.location = (0, -dist, cam_z); aim(o, (0, 0, look_z))
    cam.sensor_fit = 'VERTICAL'; cam.angle_y = 2 * math.atan(lens_h / 2 / dist)
    if dof:
        cam.dof.use_dof = True; cam.dof.focus_distance = dist; cam.dof.aperture_fstop = dof
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x = W; r.resolution_y = W * 3 // 2
    sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
    sc.cycles.volume_bounces = 0
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.view_settings.exposure = exposure
    r.filepath = OUT; r.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)


def shoe(loc, rot, upper, sole, lace, s=1.0, accent=None):
    """chaussure de sport sans marque, pointe vers +x, semelle posée en z=0, longueur 2*s"""
    root = link(bpy.data.objects.new('shoe', None)); root.location = loc; root.rotation_euler = rot; root.scale = (s, s, s)
    N, K = 60, 40

    def interp(t, pts):
        for (a, va), (b, vb) in zip(pts, pts[1:]):
            if a <= t <= b:
                u = (t - a) / (b - a); u = u * u * (3 - 2 * u)
                return va + (vb - va) * u
        return pts[-1][1]
    half = [(0, .05), (.04, .27), (.14, .34), (.42, .29), (.68, .39), (.86, .33), (.95, .22), (1, .04)]
    top = [(0, .55), (.05, .72), (.16, .70), (.30, .66), (.40, .80), (.52, .66), (.68, .47), (.85, .36), (.96, .24), (1, .08)]
    lift = [(0, .05), (.12, 0), (.66, 0), (.85, .05), (1, .2)]

    def parent(o):
        o.parent = root; return o
    # semelle intermédiaire + usure
    def slab(z0, z1, grow, m, bev):
        v, f = [], []
        for i in range(N + 1):
            t = i / N; x = -1 + 2 * t; h = interp(t, half) * grow; dz = interp(t, lift)
            thick = 1.25 if t < .3 else 1.0
            v += [(x * (1 + (grow - 1) * .3), -h, z0 + dz), (x * (1 + (grow - 1) * .3), h, z0 + dz),
                  (x * (1 + (grow - 1) * .3), h, dz + z1 * thick), (x * (1 + (grow - 1) * .3), -h, dz + z1 * thick)]
        for i in range(N):
            a, b = i * 4, i * 4 + 4
            f += [(a, b, b + 1, a + 1), (a + 1, b + 1, b + 2, a + 2), (a + 2, b + 2, b + 3, a + 3), (a + 3, b + 3, b, a)]
        f += [(0, 1, 2, 3), (N * 4 + 3, N * 4 + 2, N * 4 + 1, N * 4)]
        return parent(mod(mesh(v, f, m), 'BEVEL', width=bev, segments=3, limit_method='ANGLE', angle_limit=.6))
    slab(0, .075, 1.08, mat('#171515', .8), .02)
    slab(.07, .22, 1.12, sole, .05)
    # tige
    def ring(t, grow=1.0):
        x = -1 + 2 * t; h = interp(t, half) * grow; z0 = interp(t, lift) + .2; z1 = interp(t, top) * grow + interp(t, lift)
        out = []
        for k in range(K + 1):
            a = math.pi * k / K
            c, sn = math.cos(a), math.sin(a)
            out.append((x, -h * math.copysign(abs(c) ** .75, c), z0 + (z1 - z0) * abs(sn) ** .8))
        return out

    def shell(t0, t1, grow, m, k0=0, k1=K, steps=N, thick=0):
        v, f = [], []; n = k1 - k0 + 1
        for i in range(steps + 1):
            v += ring(t0 + (t1 - t0) * i / steps, grow)[k0:k1 + 1]
        for i in range(steps):
            for k in range(n - 1):
                a = i * n + k; f.append((a, a + n, a + n + 1, a + 1))
        o = mesh(v, f, m)
        if thick: mod(o, 'SOLIDIFY', thickness=thick, offset=1)
        return parent(o)
    shell(0, 1, 1.0, upper)
    acc = accent or lace
    shell(0, .17, 1.025, acc, steps=20, thick=.012)          # contrefort
    shell(.80, 1, 1.025, acc, steps=20, thick=.012)          # pare-pierres
    shell(.36, .74, 1.018, acc, 14, 26, steps=24, thick=.012)  # empiècement des lacets
    # col : ouverture sombre
    pts = []
    for i in range(17):
        a = 2 * math.pi * i / 16; t = .17 + .14 * math.cos(a); x = -1 + 2 * t
        pts.append((x, .19 * math.sin(a), interp(t, top) + .015))
    parent(tube(pts, .06, mat('#221d1c', .95)))
    parent(mesh([(p[0], p[1] * .9, p[2] - .03) for p in pts[:-1]], [tuple(range(16))], mat('#050404', 1, .0)))
    # lacets
    for j in range(5):
        t = .42 + j * .065
        def at(t, side):
            x = -1 + 2 * t; return (x, side, interp(t, top) * 1.02 + interp(t, lift) - abs(side) * .12 + .025)
        parent(tube([at(t, -.15), at(t + .025, 0), at(t + .05, .15)], .022, lace))
        parent(tube([at(t, .15), at(t + .025, 0), at(t + .05, -.15)], .022, lace))
    for sd in (-1, 1):
        parent(tube([(-1 + 2 * .40, 0, .86), (-1 + 2 * .36, sd * .2, .93), (-1 + 2 * .30, sd * .34, .74), (-1 + 2 * .34, sd * .42, .5)], .02, lace))
    # coutures latérales
    for k in (7, K - 7):
        parent(tube([ring(t, 1.012)[k] for t in (.14, .3, .45, .6, .75, .84)], .011, acc))
    return root
