# Blender -b --factory-startup -P film/real/studio6.py -- <set[:state]> <out dir> <samples> [width]
# The subpages' sets: one plaster room, one window, one lens. Each builder puts its own objects in it and records where they land in the picture (0..1), so the page can draw on them.
import bpy, sys, math, json, os, random
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
A = sys.argv[sys.argv.index('--') + 1:]
NAME, OUT, SPP = A[0], A[1], int(A[2]); W = int(A[3]) if len(A) > 3 else 1344
SET, STATE, VIEW = (NAME.split(':') + ['', ''])[:3]
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.expanduser('~/Documents/Codex/2026-10-23/https-www-fynd-com-https-www/work/decommerce/assets-source'); PH = SRC + '/polyhaven'
os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; random.seed(4)
BOX = {}; MOVE = {}


# ---------------------------------------------------------------- materials
def principled(name):
    m = bpy.data.materials.get(name)
    if m: return m, None, None, None
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; return m, N, L, next(n for n in N if n.type == 'BSDF_PRINCIPLED')


def plain(name, col, rough=.5, metal=0., coat=0., bump=0., scale=300, emit=0.):
    m, N, L, b = principled(name)
    if N is None: return m
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if bump:
        t = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 3; k = N.new('ShaderNodeBump'); k.inputs['Strength'].default_value = bump; k.inputs['Distance'].default_value = .002
        L.new(t.outputs['Object'], n.inputs['Vector']); L.new(n.outputs['Fac'], k.inputs['Height']); L.new(k.outputs['Normal'], b.inputs['Normal'])
    return m


def pbr(name, base, scale=1., tint=None, mono=0., nor=.6, rough=None, rot=0., gain=1.):
    """a photographed material, projected from three sides in metres; mono pulls it to grey before the tint, so one plaster serves every wall colour"""
    m, N, L, b = principled(name)
    if N is None: return m
    t = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale,) * 3; mp.inputs['Rotation'].default_value = (0, rot, 0) if isinstance(rot, float) else rot; L.new(t.outputs['Object'], mp.inputs['Vector'])
    def im(sfx, colour):
        p = f'{PH}/tex/{base}_{sfx}.jpg'; p = p if os.path.exists(p) else f'{SRC}/textures/{base}_{sfx}.jpg'
        if not os.path.exists(p): return None
        n = N.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(p, check_existing=True); n.projection = 'BOX'; n.projection_blend = .2
        if not colour: n.image.colorspace_settings.name = 'Non-Color'
        L.new(mp.outputs['Vector'], n.inputs['Vector']); return n
    d = im('diff', True); c = d.outputs['Color']
    if mono: h = N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = 1 - mono; L.new(c, h.inputs['Color']); c = h.outputs['Color']
    if gain != 1.: g = N.new('ShaderNodeBrightContrast'); g.inputs['Bright'].default_value = gain - 1; L.new(c, g.inputs['Color']); c = g.outputs['Color']
    if tint: x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; L.new(c, x.inputs[6]); x.inputs[7].default_value = (*tint, 1); c = x.outputs[2]
    L.new(c, b.inputs['Base Color']); r = im('rough', False)
    if rough is not None: b.inputs['Roughness'].default_value = rough
    elif r: L.new(r.outputs['Color'], b.inputs['Roughness'])
    n = im('nor', False)
    if n and nor: k = N.new('ShaderNodeNormalMap'); k.inputs['Strength'].default_value = nor; L.new(n.outputs['Color'], k.inputs['Color']); L.new(k.outputs['Normal'], b.inputs['Normal'])
    return m


OAK = lambda: pbr('oak', 'oak_veneer_01', 1.1, (.98, .76, .50), nor=.6, rot=(0, math.pi / 2, 0)); OAKV = lambda: pbr('oakv', 'oak_veneer_01', 1.1, (.90, .69, .45), nor=.6); OAKD = lambda: pbr('oakd', 'oak_veneer_01', 1.1, (.55, .44, .33), nor=.4)
BRASS = lambda: plain('brass', (.60, .43, .19), .27, 1., bump=.05); STEEL = lambda: plain('steel', (.60, .61, .60), .28, 1.); WHITE = lambda: plain('screen', (1, 1, 1), .5, emit=1.6); INK = lambda: plain('ink', (.014, .018, .016), .34, coat=.4); FOREST = lambda: plain('forest', (.018, .062, .043), .42, coat=.15, bump=.1)
CREAM = lambda: plain('cream', (.62, .565, .45), .55, bump=.1); PAPER = lambda: plain('paper', (.78, .72, .60), .8, bump=.12, scale=500); KRAFT = lambda: plain('kraft', (.40, .245, .12), .82, bump=.35, scale=90); TAPE = lambda: plain('tape', (.36, .235, .125), .42, coat=.2)
def KNIT(n, c): return pbr('knit_' + n, 'knit', 5.5, tuple(v ** 1.35 for v in c), mono=1., nor=1.5, rough=.95, gain=1.05)


# ---------------------------------------------------------------- shapes. x right, y away, z up, metres. The wall is y = 0
def box(size, loc, m, bevel=.004, seg=3, rot=None, name='box'):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel: k = o.modifiers.new('b', 'BEVEL'); k.width = min(bevel, min(size) * .49); k.segments = seg; k.limit_method = 'NONE'
    if rot: o.rotation_euler = rot
    o.data.materials.append(m); [setattr(p, 'use_smooth', bool(bevel)) for p in o.data.polygons]; return o


def slab(w, h, d, r, loc, m, soft=.003):
    """a rounded rectangle facing the camera: phones, screens, tiles"""
    v = [(sx * (w / 2 - r) + r * math.cos(a0 + i * math.pi / 24), sz * (h / 2 - r) + r * math.sin(a0 + i * math.pi / 24)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, math.pi / 2), (-1, -1, math.pi), (1, -1, 1.5 * math.pi)) for i in range(13)]; n = len(v)
    me = bpy.data.meshes.new('slab'); me.from_pydata([(x, y, z) for y in (-d / 2, d / 2) for x, z in v], [], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]); me.update(); o = bpy.data.objects.new('slab', me); S.collection.objects.link(o); o.location = loc; me.materials.append(m)
    if soft: k = o.modifiers.new('b', 'BEVEL'); k.width = soft; k.segments = 3; k.limit_method = 'ANGLE'; k.angle_limit = math.radians(50)
    return o


def cyl(r, h, loc, m, rot=(0, 0, 0), bevel=.003, v=96, r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=loc, rotation=rot); o = bpy.context.object
    if bevel: k = o.modifiers.new('b', 'BEVEL'); k.width = bevel; k.segments = 3; k.limit_method = 'ANGLE'
    o.data.materials.append(m); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o


def ring(R, r, loc, m, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_segments=160, minor_segments=28, major_radius=R, minor_radius=r, location=loc, rotation=rot); o = bpy.context.object; o.data.materials.append(m); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o


def tube(pts, r, m):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; s = c.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
    for p, q in zip(s.bezier_points, pts): p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'
    o = bpy.data.objects.new('tube', c); S.collection.objects.link(o); c.materials.append(m); return o


def prop(n, loc, size, rz=0.):
    """a Poly Haven model, scaled so its largest side is size and stood on loc"""
    p = f'{PH}/{n}/{n}.gltf'
    if not os.path.exists(p): print('missing prop', n); return None
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p); new = [o for o in bpy.data.objects if o not in old]; bpy.context.view_layer.update(); ms = [o for o in new if o.type == 'MESH']
    e = bpy.data.objects.new('p_' + n, None); S.collection.objects.link(e)
    for o in new:
        if o.parent is None: o.parent = e
    v = [o.matrix_world @ Vector(c) for o in ms for c in o.bound_box]; lo = Vector([min(q[i] for q in v) for i in range(3)]); hi = Vector([max(q[i] for q in v) for i in range(3)]); k = size / max(hi - lo); mid = (lo + hi) / 2
    c, s = math.cos(rz), math.sin(rz); off = Vector((mid.x * c - mid.y * s, mid.x * s + mid.y * c, lo.z)) * k; e.scale = (k,) * 3; e.rotation_euler = (0, 0, rz); e.location = Vector(loc) - off; return e


def folded(loc, w, m, n=1, d=.26, h=.055, turn=0., lim=99):
    """folded knitwear: each piece is two soft slabs with a rolled front edge"""
    x, y, z = loc
    for i in range(n):
        M = m[i % len(m)] if isinstance(m, (list, tuple)) else m; jx = random.uniform(-.008, .008); r = turn + random.uniform(-.02, .02)
        for j in range(2):
            if i * 2 + j >= lim: break
            o = box((w * (1 - .02 * j), d, h * .56), (x + jx, y, z + h * (.27 + j * .46)), M, h * .27, 7, (random.uniform(-.006, .006), random.uniform(-.008, .008), r)); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2
            t = bpy.data.textures.new('w', 'CLOUDS'); t.noise_scale = .11; k = o.modifiers.new('w', 'DISPLACE'); k.texture = t; k.strength = .009; k.mid_level = .5; k.texture_coords = 'GLOBAL'
        z += h * .98
    return z


def carton(w, d, h, loc, rot=0., label=False):
    x, y, z = loc; e = bpy.data.objects.new('carton', None); S.collection.objects.link(e); P = [box((w, d, h), (0, 0, h / 2), KRAFT(), .0035, 2), box((w * .2, d + .0016, h + .0016), (0, 0, h / 2), TAPE(), .0005, 1)]
    if label: P.append(box((w * .3, .001, h * .34), (w * .27, -d / 2 - .0012, h * .34), PAPER(), 0))
    for o in P: o.parent = e
    e.location = (x, y, z); e.rotation_euler = (0, 0, rot); return e


def label(x, y, z, w, h, name=None):
    box((w + .014, .006, h + .014), (x, y, z), BRASS(), .002, 2); box((w, .003, h), (x, y - .003, z), PAPER(), .0008, 1); [cyl(.003, .004, (x + s * (w / 2 + .0035), y - .0035, z), BRASS(), (math.pi / 2, 0, 0), .001, 16) for s in (-1, 1)]
    if name: rec(name, x, y - .005, z, w, h)


def screen(x, z, w, h, y, bez=.014, deep=.022, name=None, m=None, corner=.016):
    slab(w + 2 * bez, h + 2 * bez, deep, corner + bez * .8, (x, y, z), m or INK(), .004); slab(w, h, .002, corner, (x, y - deep / 2 - .0006, z), WHITE(), 0)
    if name: rec(name, x, y - deep / 2 - .0016, z, w, h)


def paperbag(loc, w, d, h, m):
    x, y, z = loc; t = .002; box((w, t, h), (x, y - d / 2, z + h / 2), m, .0006, 1); box((w, t, h), (x, y + d / 2, z + h / 2), m, .0006, 1); [box((t, d, h), (x + s * w / 2, y, z + h / 2), m, .0006, 1) for s in (-1, 1)]; box((w, d, t), (x, y, z + t), m, 0)
    for s in (-1, 1): tube([(x - w * .2, y + s * d / 2, z + h - .02), (x - w * .17, y + s * d / 2, z + h + .055), (x, y + s * d / 2, z + h + .085), (x + w * .17, y + s * d / 2, z + h + .055), (x + w * .2, y + s * d / 2, z + h - .02)], .0036, m)


# ---------------------------------------------------------------- the room
CZ, HALF = 1.0, 1.6                                              # the picture shows 3.2 x 1.8 m of the wall
def room(tint, top=.46, counter='oak', depth=.62):
    box((9, .05, 5), (0, .025, 1.5), pbr('wall', 'painted_plaster_wall', .62, tint, mono=1., nor=.8, rough=.92, gain=1.0), 0)
    if counter in ('oak', 'marble'):
        M = OAK() if counter == 'oak' else pbr('marble', 'marble_01', .9, (1.02, .99, .94), mono=.6, nor=.1, rough=.22, gain=1.2)
        box((9, depth, .055), (0, -depth / 2, top - .0275), M, .006, 4); box((9, .03, 1.4), (0, -depth + .05, top - .755), OAKV() if counter == 'marble' else OAK(), .002)
        if counter == 'oak': box((9, .012, .012), (0, -depth + .034, top - .062), OAKD(), 0)
    else:
        M = pbr('floor', 'wood_floor', .8, (1.0, .88, .72), nor=.5) if counter == 'floor' else pbr('floor', 'smooth_concrete_floor', .6, (.92, .92, .9), mono=.5, nor=.4)
        box((9, 6, .05), (0, -3, top - .025), M, 0)
        if counter == 'floor': box((9, .02, .11), (0, -.01, top + .055), CREAM(), .004)
    cam = bpy.data.cameras.new('c'); cam.sensor_width = 36; D = 6.4; cam.lens = 36 * D / (2 * HALF); o = bpy.data.objects.new('c', cam); S.collection.objects.link(o); o.location = (0, -D, CZ); o.rotation_euler = (math.pi / 2, 0, 0); S.camera = o
    cam.dof.use_dof = True; cam.dof.focus_distance = D - .3; cam.dof.aperture_fstop = 9
    def area(loc, to, size, e, col, spread=math.pi):
        l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.color = col; l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.spread = spread; q = bpy.data.objects.new('a', l); S.collection.objects.link(q); q.location = loc; q.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return q
    area((-4.2, -4.6, 4.3), (.5, 0, .75), (.8, .8), 235, (1, .87, .70), 1.1)                   # the sun side of the window
    area((-2.6, -5.2, 2.8), (.3, 0, .9), (3.2, 2.2), 30, (.95, .97, 1)); area((3.4, -4.4, 2.6), (.2, 0, .9), (2.2, 2.2), 10, (1, .95, .88))
    G = plain('gobo', (0, 0, 0), 1.)
    def pane(R, c, u, v, w_, h_):                                     # one board of the window frame, square to the light, unseen by the camera
        o = c + R @ Vector((u, v, 0)); a, b = R @ Vector((w_ / 2, 0, 0)), R @ Vector((0, h_ / 2, 0)); me = bpy.data.meshes.new('pane'); me.from_pydata([o - a - b, o + a - b, o + a + b, o - a + b], [], [(0, 1, 2, 3)]); me.update(); x = bpy.data.objects.new('pane', me); S.collection.objects.link(x); me.materials.append(G); x.visible_camera = False
    p1, p2 = Vector((-5.0, -3.4, 3.3)), Vector((-.62, 0, 1.12)); l = bpy.data.lights.new('sun', 'SPOT'); l.energy = 2100; l.color = (1, .87, .68); l.shadow_soft_size = .022; l.spot_size = math.radians(34); l.spot_blend = .5; q = bpy.data.objects.new('sun', l); S.collection.objects.link(q); q.location = p1; e2 = (p2 - p1).to_track_quat('-Z', 'Y').to_euler(); q.rotation_euler = e2; g0 = p1 + (p2 - p1).normalized() * 2.2; R3 = e2.to_matrix()
    R3 = R3 @ Matrix.Rotation(math.radians(-9), 3, 'Z')
    for u, v_, w_, h_ in ((-1.31, 0, 2.0, 5), (1.31, 0, 2.0, 5), (0, 1.42, 5, 2.0), (0, -1.42, 5, 2.0), (0, 0, .045, 3), (0, .14, 3, .034), (0, -.15, 3, .034)): pane(R3, g0, u, v_, w_, h_)
    col = bpy.data.collections.new('frame'); [col.objects.link(x) for x in bpy.data.objects if x.name.startswith('pane')]
    for x in bpy.data.objects:                                        # the frame shapes only the window light
        if x.type == 'LIGHT' and x.name != 'sun': x.light_linking.blocker_collection = col; [setattr(c.light_linking, 'link_state', 'EXCLUDE') for c in col.collection_objects]
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.93, .95, 1, 1); bg.inputs[1].default_value = .23


def rec(name, x, y, z, w, h):
    BOX[name] = (x, y, z, w, h)


# ---------------------------------------------------------------- the sets
def b2b():
    room((.56, .63, .68), .34, 'concrete'); X, Y, Z = .74, -.62, .34; bw, bd, bh = .172, .30, .142; w = 6 * bw
    for i in range(3): box((.10, .62, .075), (X + (i - 1) * (w / 2 - .06), Y, Z + .0375 + .018), OAKV(), .003)
    for i in range(7): box((w + .06, .075, .018), (X, Y - .27 + i * .09, Z + .102), OAKV(), .002)
    for i in range(3): box((w + .06, .09, .018), (X, Y - .26 + i * .26, Z + .009), OAKV(), .002)
    top = Z + .111
    for r in range(6):
        for c in range(6):
            x, z = X + (c - 2.5) * bw, top + r * bh
            rec(f'c{r * 6 + c}', x, Y - .30, z + bh / 2, bw, bh)
            if STATE != 'empty' and not (VIEW and r * 6 + c > 21):
                for k in (0, 1): carton(bw - .003, bd - .004, bh - .0015, (x + random.uniform(-.001, .001), Y - .15 + k * bd, z), random.uniform(-.004, .004), k == 0 and (c + r) % 3 == 0)
    prop('potted_plant_01', (1.50, -.25, Z), .62, .6); carton(.30, .26, .22, (-.12, -.32, Z), .22, True); carton(.22, .2, .16, (-.10, -.34, Z + .22), -.2)
    if VIEW: return
    box((.30, .014, .42), (-.02, -.008, 1.18), OAK(), .004); box((.25, .004, .34), (-.02, -.018, 1.165), PAPER(), .001); box((.09, .012, .03), (-.02, -.022, 1.355), STEEL(), .004); rec('note', -.02, -.02, 1.165, .25, .34)


def endless():
    room((.47, .52, .37), .30, 'floor'); X, cw, ch, t, d = .72, .355, .355, .022, .33; w, h = 4 * cw + 5 * t, 3 * ch + 4 * t; z0 = .30 + .07; y = -d / 2 - .01
    box((w, .012, h), (X, -.012, z0 + h / 2), OAKD(), 0)
    for i in range(5): box((t, d, h), (X - w / 2 + t / 2 + i * (cw + t), y, z0 + h / 2), OAKV(), .002)
    for i in range(4): box((w, d + .004, t), (X, y, z0 + t / 2 + i * (ch + t)), OAK(), .002)
    box((w - .04, d - .06, .07), (X, y + .02, .335), OAKD(), .002); M = KNIT('rose', (.92, .56, .52))
    for r in range(3):
        for c in range(4):
            x, z = X - w / 2 + t + cw / 2 + c * (cw + t), z0 + t + (2 - r) * (ch + t); rec(f'c{r * 4 + c}', x, -d - .01, z + ch / 2, cw, ch); label(x, -d - .016, z - t / 2, .13, .034, f'l{r * 4 + c}')
            if STATE != 'empty': folded((x, y - .02, z), .25, M, 3, .25, .062)
    prop('potted_plant_04', (-.30, -.30, .30), .50, .4)


def oms():
    room((.50, .575, .61), .46); X, Z, w, h, d = .70, .46, .46, .92, .36
    for i in range(3):
        x = X + (i - 1) * (w + .035); box((w, .012, h), (x, -.02, Z + h / 2 + .03), OAKD(), 0); [box((.022, d, h), (x + s * (w / 2 - .011), -d / 2 - .02, Z + h / 2 + .03), OAKV(), .002) for s in (-1, 1)]; [box((w, d, .022), (x, -d / 2 - .02, Z + .03 + q), OAK(), .002) for q in (.011, h - .011, h * .5)]
        box((w - .05, .016, h * .42), (x, -d - .012, Z + .03 + h * .25), FOREST(), .004); box((w * .5, .014, .035), (x, -d - .024, Z + .03 + h * .385), BRASS(), .006, 4); box((w * .42, .016, .010), (x, -d - .028, Z + .03 + h * .385), INK(), .002)
        label(x, -d - .024, Z + .03 + h * .20, .25, .105, f'l{i}'); rec(f's{i}', x, -d - .03, Z + .03 + h * .75, w - .05, h * .45); rec(f'b{i}', x, -d - .03, Z + .03 + h / 2, w, h)
    k = KNIT('oat', (.86, .78, .64)); g = KNIT('sage', (.46, .54, .42)); b = KNIT('navy', (.16, .20, .30))
    folded((X - w - .035, -.2, Z + .03 + h * .5 + .012), .26, [b, k, b], 3, .24, .05); [carton(.13, .16, .10, (X + w + .035 + q, -.2, Z + .03 + h * .5 + .011 + v), q, True) for q, v in ((-.085, 0), (.07, 0), (-.01, .10))]; carton(.17, .17, .12, (X + w + .10, -.18, Z + .03 + h * .5 + .111 + .1), .1) if 0 else None
    folded((X + w * .0, -.2, Z + .03 + h * .5 + .012), .24, [g], 1, .22, .05) if 0 else None
    cyl(.050, .010, (-.13, -.40, Z + .005), OAKD()); bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=.044, location=(-.13, -.40, Z + .012)); o = bpy.context.object; o.data.materials.append(BRASS()); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; cyl(.007, .018, (-.13, -.40, Z + .062), BRASS())
    prop('ceramic_vase_02', (X - w - .06, -.18, Z + .03 + h), .20); prop('wooden_bowl_01', (X, -.18, Z + .03 + h), .22, .1); prop('potted_plant_02', (X + w + .06, -.2, Z + .03 + h), .30, .8)


def wms():
    room((.62, .585, .50), .30, 'concrete'); X, cw, ch, t, d = .67, .206, .30, .02, .42; w = 7 * cw; z0 = .30
    for x in (X - w / 2 - .02, X + w / 2 + .02):
        for y in (-.03, -d): box((.032, .032, 1.32), (x, y, z0 + .66), FOREST(), .003); [box((.034, .002, .008), (x, y - .017, z0 + .06 + q * .05), INK(), 0) for q in range(25)] if y < -.1 else None
    kf, sg, cr = KRAFT(), plain('bin1', (.30, .37, .30), .6, bump=.15), plain('bin2', (.62, .55, .42), .6, bump=.15); cols = [KNIT('navy', (.16, .20, .30)), KNIT('oat', (.86, .78, .64)), KNIT('rust', (.62, .30, .20)), KNIT('sage', (.46, .54, .42)), KNIT('rose', (.92, .56, .52))]
    for r in range(3):
        z = z0 + .14 + (2 - r) * (ch + .085); box((w + .06, d, t), (X, -d / 2 - .015, z), OAK(), .002); box((w + .07, .014, .062), (X, -d - .02, z - .012), FOREST(), .003)
        for c in range(7):
            x = X - w / 2 + cw / 2 + c * cw; m = (sg, cr, kf)[(c * 2 + r) % 3]; bw, bh, bd = cw - .026, .165, .34; zz = z + t / 2; yy = -d / 2 - .02
            box((bw, .008, bh * .62), (x, yy - bd / 2, zz + bh * .31), m, .003); [box((.008, bd, bh), (x + s * (bw / 2 - .004), yy, zz + bh / 2), m, .003) for s in (-1, 1)]; box((bw, .008, bh), (x, yy + bd / 2, zz + bh / 2), m, .003); box((bw, bd, .008), (x, yy, zz + .006), m, 0)
            if (c + r) % 4 == 3: [carton(.075, .1, .075, (x + q, yy + .02, zz + .02 + v), q * 2) for q, v in ((-.045, .03), (.045, .03), (0, .105))]
            else: folded((x, yy + .01, zz + .03), bw - .045, [cols[(c * 3 + r) % 5], cols[(c + r * 2) % 5]], 3, .24, .05)
            label(x, -d - .031, z - .012, .115, .036, f'l{r * 7 + c}'); rec(f'c{r * 7 + c}', x, yy - bd / 2 - .01, zz + .13, cw - .01, .27)
    y = -1.25; x = -.10; box((.115, .034, .235), (x, y, .775), INK(), .02, 8); box((.093, .002, .155), (x, y - .0185, .80), WHITE(), .006); rec('hand', x, y - .02, .80, .093, .155); box((.05, .03, .17), (x, y + .012, .592), INK(), .014, 6); box((.075, .012, .02), (x, y - .017, .70), plain('key', (.75, .5, .12), .4), .006); cyl(.12, .014, (x, y, .5), OAK()); cyl(.022, .20, (x, y, .40), OAKV()); cyl(.10, .014, (x, y, .307), OAKD())


def shipping():
    room((.74, .665, .52), .46); X, Z = .55, .46
    base = box((.62, .40, .20), (X, -.30, Z + .11), CREAM(), .035, 10); box((.54, .34, .02), (X, -.30, Z + .008), INK(), .004); box((.30, .16, .10), (X, -.28, Z + .25), CREAM(), .03, 8)
    cyl(.30, .085, (X, -.34, Z + .50), CREAM(), (math.pi / 2, 0, 0), .02); cyl(.268, .012, (X, -.386, Z + .50), WHITE(), (math.pi / 2, 0, 0), .001, 160); ring(.276, .013, (X, -.388, Z + .50), BRASS()); rec('dial', X, -.394, Z + .50, .536, .536)
    box((.05, .05, .10), (X, -.27, Z + .83), STEEL(), .006); box((.66, .40, .016), (X, -.27, Z + .888), STEEL(), .006, 4); carton(.38, .28, .22, (X, -.27, Z + .897), .0, True); rec('parcel', X, -.42, Z + 1.0, .38, .22)
    P = box((.44, .34, .26), (1.24, -.30, Z + .135), CREAM(), .045, 10); box((.38, .20, .02), (1.24, -.34, Z + .272), INK(), .008, 4); box((.35, .012, .016), (1.24, -.34, Z + .284), STEEL(), .002); rec('slot', 1.24, -.34, Z + .288, .33, .5); cyl(.018, .012, (1.40, -.474, Z + .07), FOREST(), (math.pi / 2, 0, 0)); box((.12, .004, .034), (1.11, -.472, Z + .07), BRASS(), .003)
    prop('medical_tape', (.02, -.38, Z), .11, .3); prop('ceramic_vase_01', (-.10, -.24, Z), .22); carton(.20, .18, .10, (.12, -.16, Z), .1)


def marketplaces():
    room((.80, .69, .52), .46); Z, w, h, d = .46, .42, .30, .34
    for i in range(3):
        x = .20 + i * .52; t = .018; M = OAK(); y = -.32; box((w, t, h), (x, y - d / 2, Z + h / 2), M, .004); box((w, t, h * 1.35), (x, y + d / 2, Z + h * .675), OAKD(), .004); [box((t, d, h), (x + s * (w / 2 - t / 2), y, Z + h / 2), OAKV(), .004) for s in (-1, 1)]; box((w, d, t), (x, y, Z + t / 2), OAKD(), 0)
        label(x, y - d / 2 - .012, Z + h * .5, .27, .125, f'l{i}'); rec(f'b{i}', x, y - d / 2 - .012, Z + h / 2, w, h); rec(f'r{i}', x, y, Z + h + .13, w - .06, .27)
        tube([(x, -.0, Z + 1.06), (x, -.20, Z + 1.06), (x, y + .02, Z + 1.04), (x, y, Z + .93), (x, y, Z + .84)], .034, BRASS()); ring(.036, .009, (x, y, Z + .84), BRASS(), (0, 0, 0)); cyl(.066, .014, (x, -.008, Z + 1.06), BRASS(), (math.pi / 2, 0, 0)); cyl(.030, .004, (x, y, Z + .838), INK()); rec(f'p{i}', x, y, Z + .84, .07, .07)
    prop('potted_plant_02', (-.22, -.24, Z), .30, .4)


def coins():
    S.render.film_transparent = True; bpy.ops.object.select_all(action='DESELECT'); room((.8, .8, .8)); [setattr(o, 'hide_render', True) for o in list(bpy.data.objects) if o.type == 'MESH' and not o.name.startswith('coin')]
    for i in range(62): o = cyl(.045, .0085, (random.uniform(-.0016, .0016), -.4, .46 + i * .0091), BRASS(), (0, 0, random.random() * 6), .0016, 72); o.name = 'coin'
    S.camera.data.lens *= 2.9; S.camera.rotation_euler = (math.pi / 2 - .035, 0, 0); S.camera.location.z = .745 + .22; rec('coin', 0, -.4, .742, .09, .564)


def clock():
    room((.55, .63, .50), .44); X, Zc, R = .62, 1.09, .455; cyl(R + .02, .07, (X, -.045, Zc), FOREST(), (math.pi / 2, 0, 0), .02, 160); cyl(R, .012, (X, -.085, Zc), WHITE(), (math.pi / 2, 0, 0), .001, 200); ring(R + .008, .020, (X, -.09, Zc), BRASS()); rec('dial', X, -.095, Zc, 2 * R, 2 * R); Z = .44
    prop('wicker_basket_01', (.02, -.30, Z), .46, 0.)
    for i, (n, s) in enumerate((('food_lime_01', .075), ('food_apple_01', .085), ('lemon', .085), ('food_avocado_01', .10), ('food_apple_01', .085), ('food_lime_01', .075), ('food_pears_asian_01', .09), ('lemon', .08))): prop(n, (-.105 + (i % 4) * .083, -.36 + (i // 4) * .10, Z + .085 + (i % 2) * .02), s, i * 1.3)
    paperbag((1.30, -.28, Z), .24, .15, .32, KRAFT()); [prop(n, (1.30 + dx, -.28 + dy, Z + .26), s, dx * 9) for n, dx, dy, s in (('food_apple_01', -.06, -.02, .085), ('lemon', .05, -.03, .085), ('food_avocado_01', 0, .03, .11), ('sweet_potato', .07, .03, .15))]
    prop('yellow_onion', (.36, -.36, Z), .085, 1); prop('food_apple_01', (1.04, -.40, Z), .085, 2); prop('potted_plant_02', (1.52, -.2, Z), .30, .5)


def selfcheckout():
    room((.54, .66, .59), .46); Z = .46; prop('wicker_basket_01', (.08, -.34, Z), .42, 0.); rec('basket', .08, -.45, Z + .20, .36, .2); C = [(.13, .17, .27), (.80, .74, .62), (.07, .20, .13), (.70, .44, .34), (.56, .66, .74), (.42, .27, .17)]; HH = [.262, .248, .270, .196, .208, .190]
    for i in range(6):                                                 # three behind, three in front; the ones behind are scanned first
        back = i < 3; x = -.030 + (i % 3) * .112 + (.006 if back else -.004); y = -.295 if back else -.385; lo = .185 if back else .118; rec(f'i{i}', x, y, Z + (lo + HH[i] + .02) / 2, .114, HH[i] + .02 - lo)
        if STATE == 'empty': continue
        M = KNIT(f'k{i}', C[i]); old = set(bpy.data.objects); MOVE[i] = old
        for j in (0, 1, 2):
            h = HH[i] - .03 - j * .009; o = box((.116 - .004 * j, .030, h), (x, y + j * .024 - .024, Z + .03 + h / 2), M, .0145, 7, (0, random.uniform(-.03, .03), random.uniform(-.03, .03))); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2; q = bpy.data.textures.new('w', 'CLOUDS'); q.noise_scale = .10; k = o.modifiers.new('w', 'DISPLACE'); k.texture = q; k.strength = .008; k.mid_level = .5; k.texture_coords = 'GLOBAL'
        MOVE[i] = set(bpy.data.objects) - old
    box((.06, .05, .36), (.70, -.17, Z + .18), STEEL(), .012, 6); box((.30, .22, .014), (.70, -.20, Z + .007), STEEL(), .006, 4); screen(.70, Z + .68, .92, .62, -.22, name='screen'); box((.20, .15, .05), (.70, -.46, Z + .025), INK(), .012, 6); box((.15, .10, .004), (.70, -.465, Z + .052), plain('glass', (.10, .02, .02), .08, coat=1.), .004); rec('scan', .70, -.465, Z + .06, .16, .1)
    paperbag((1.32, -.30, Z), .32, .18, .36, plain('bagg', (.022, .072, .050), .7, bump=.2)); rec('bag', 1.32, -.30, Z + .34, .32, .1); prop('potted_plant_02', (1.56, -.16, Z), .26, .5)


def pos():
    room((.74, .50, .39), .46, 'marble'); Z = .46; screen(.62, Z + .60, 1.02, .60, -.24, .018, .026, 'screen'); box((.06, .05, .28), (.62, -.20, Z + .14), STEEL(), .012, 6); box((.36, .24, .014), (.62, -.24, Z + .007), STEEL(), .006, 4)
    box((.34, .30, .006), (.12, -.42, Z + .004), KRAFT(), .002, 2, (0, 0, .12)); folded((.12, -.42, Z + .008), .25, KNIT('navy', (.13, .17, .27)), 1, .23, .05, .12)
    screen(1.17, Z + .165, .105, .125, -.44, .012, .03, 'reader'); box((.129, .034, .15), (1.17, -.44, Z + .075), INK(), .014, 6); [box((.026, .006, .013), (1.17 + (i % 3 - 1) * .034, -.459, Z + .072 - (i // 3) * .021), plain('keys', (.10, .11, .10), .5), .003) for i in range(9)]
    paperbag((1.42, -.30, Z), .22, .14, .28, plain('bagg', (.022, .072, .050), .7, bump=.2)); prop('potted_plant_04', (-.18, -.20, Z), .26, .4)


def clienteling():
    room((.62, .56, .63), .30, 'floor'); z = 1.50; tube([(.02, -.20, z), (.7, -.20, z), (1.46, -.20, z)], .012, BRASS()); [(box((.022, .20, .022), (x, -.10, z), BRASS(), .006, 4), cyl(.034, .012, (x, -.006, z), BRASS(), (math.pi / 2, 0, 0))) for x in (.10, 1.38)]; [cyl(.02, .02, (x, -.20, z), BRASS(), (0, math.pi / 2, 0), .006) for x in (.012, 1.468)]
    for i in range(4): rec(f'h{i}', .21 + i * .355, -.20, z, .33, .33)
    box((1.05, .36, .09), (.74, -.42, .30 + .335), KNIT('bench', (.36, .43, .35)), .035, 8); [box((.035, .035, .29), (.74 + sx * .46, -.42 + sy * .13, .30 + .145), OAKV(), .004) for sx in (-1, 1) for sy in (-1, 1)]; box((1.0, .30, .03), (.74, -.42, .30 + .28), OAK(), .004); folded((1.06, -.42, .30 + .38), .24, [KNIT('oat', (.86, .78, .64)), KNIT('rust', (.62, .30, .20))], 2, .22, .05); prop('potted_plant_04', (-.22, -.30, .30), .52, .4)


def storefront():
    room((.76, .575, .51), .46); Z = .46; screen(.80, Z + .655, .575, 1.17, -.26, .016, .024, 'phone', corner=.058); box((.34, .20, .02), (.80, -.24, Z + .010), INK(), .006, 4); box((.30, .05, .05), (.80, -.25, Z + .04), INK(), .01, 4)
    box((.52, .30, .012), (.14, -.36, Z + .008), OAKD(), 0); [box(s, l, OAK(), .004) for s, l in (((.54, .014, .055), (.14, -.51, Z + .028)), ((.54, .014, .055), (.14, -.21, Z + .028)), ((.014, .30, .055), (-.123, -.36, Z + .028)), ((.014, .30, .055), (.403, -.36, Z + .028)), ((.010, .29, .045), (.052, -.36, Z + .025)), ((.010, .29, .045), (.228, -.36, Z + .025)))]
    for x, m in ((-.035, 'navy'), (.14, 'oat'), (.315, 'sage')): folded((x, -.36, Z + .014), .135, KNIT(m, {'navy': (.16, .20, .30), 'oat': (.86, .78, .64), 'sage': (.46, .54, .42)}[m]), 2, .22, .042)
    prop('potted_plant_02', (1.32, -.24, Z), .46, .5); prop('ceramic_vase_01', (1.52, -.40, Z), .22)


exec(open(HERE + '/studio6b.py', encoding='utf-8').read())
exec(open(HERE + '/studio7.py', encoding='utf-8').read())
exec(open(HERE + '/ads.py', encoding='utf-8').read())
({'b2b': b2b, 'oms': oms, 'wms': wms, 'shipping': shipping, 'marketplaces': marketplaces, 'coins': coins, 'quick-commerce': clock, 'self-checkout': selfcheckout, 'pos': pos, 'clienteling': clienteling, 'storefront': storefront, **MORE, **ADS})[SET]()

# ---------------------------------------------------------------- closer views: b from the left with the object on the right, c from the right with the object on the left; the set wears what the live page shows on it
def wear():
    for k, (x, y, z, w, h) in list(BOX.items()):
        f = os.path.normpath(HERE + f"/../studio/crop/{SET + '_' + STATE if SET in ('blocks', 'trades') else SET}_{k}.png")
        if not os.path.exists(f): continue
        m, N, L, b = principled('wear_' + k); i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(f); live = k in ('phone', 'screen', 'till', 'lap', 'reader', 'hand')
        g = N.new('ShaderNodeGamma'); g.inputs['Gamma'].default_value = 2.1 if live else 1.25; L.new(i.outputs['Color'], g.inputs['Color']); L.new(g.outputs['Color'], b.inputs['Emission Color' if live else 'Base Color']); b.inputs['Roughness'].default_value = .45
        if live: b.inputs['Base Color'].default_value = (.01, .01, .01, 1); b.inputs['Emission Strength'].default_value = 5.2
        d = k == 'dial'; P = [(math.cos(q * math.pi / 64) * w * .4915, math.sin(q * math.pi / 64) * h * .4915) for q in range(128)] if d else [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
        me = bpy.data.meshes.new('wear'); me.from_pydata([(x + u, y - .0016, z + v) for u, v in P], [], [tuple(range(len(P)))]); uv = me.uv_layers.new(); [setattr(uv.data[j], 'uv', (P[j][0] / w + .5, P[j][1] / h + .5)) for j in range(len(P))]; me.update(); o = bpy.data.objects.new('wear', me); S.collection.objects.link(o); me.materials.append(m)
        if k == 'lap': me.transform(Matrix.Translation((0, 0, 0)) @ Matrix.Translation((x, y - .0055, z)) @ Matrix.Rotation(-.20, 4, 'X') @ Matrix.Diagonal((1, 1, 1 / math.cos(.20), 1)) @ Matrix.Translation((-x, -y + .0016, -z)))


if STATE == 'named': wear()
if STATE.startswith('cut'):
    S.render.film_transparent = True; me_ = set().union(*MOVE.values()) if STATE == 'cut' else MOVE[int(STATE[3:])]; front = set().union(*(MOVE[k] for k in MOVE if k > 2)) if STATE != 'cut' and int(STATE[3:]) < 3 else set(); every = set().union(*MOVE.values())
    for o in list(bpy.data.objects):
        if o in me_: continue
        if o in every and o not in front: o.visible_camera = False
        elif o.type in ('MESH', 'CURVE'): o.is_holdout = True; o.visible_diffuse = False
    next(n for n in S.world.node_tree.nodes if n.type == 'BACKGROUND').inputs[1].default_value = .95
if VIEW:
    if SET == 'marketplaces': [stack(.20 + i * .52 + (q - 2) * .068, -.32, .46 + .012, n, .031) for i, N_ in enumerate(((66, 63, 68, 61, 64), (54, 52, 56, 0, 0), (52, 0, 0, 0, 0))) for q, n in enumerate(N_) if n]
    if SET == 'clienteling': [garment(f, .21 + i * .355, -.20, 1.50, .50) for i, f in enumerate(('f_denim', 'f_stripe', 'f_navy', 'f_olive'))]
    wear(); q = list(BOX.values()); x0, x1, z0, z1 = min(v[0] - v[3] / 2 for v in q), max(v[0] + v[3] / 2 for v in q), min(v[2] - v[4] / 2 for v in q), max(v[2] + v[4] / 2 for v in q); s = -1 if VIEW == 'b' else 1
    if SET in AT: x0, x1, z0, z1 = AT[SET]
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; wide = max((x1 - x0) / .50, (z1 - z0) * 16 / 9 / .74, 1.5); at = Vector((cx, -.25, cz)); c = S.camera; c.location = at + Vector((s * 1.55, -3.35, .34 if VIEW == 'b' else .52)); d = (at - c.location).length
    c.rotation_euler = (at - c.location).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = 36 * d / wide; c.data.shift_x = s * .215; c.data.shift_y = .012; c.data.dof.focus_distance = d - .1; c.data.dof.aperture_fstop = 5.6

# ---------------------------------------------------------------- render
r = S.render; r.engine = 'CYCLES'; r.resolution_x = W; r.resolution_y = round(W * 9 / 16); r.resolution_percentage = 100
try:
    P = bpy.context.preferences.addons['cycles'].preferences; P.compute_device_type = 'METAL'; P.get_devices(); [setattr(d, 'use', d.type == 'METAL') for d in P.devices]; S.cycles.device = 'GPU'
except Exception as x: print('cpu', x)
S.cycles.samples = SPP; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.denoising_use_gpu = True; S.render.threads_mode = 'FIXED'; S.render.threads = 3; S.cycles.max_bounces = 7; S.cycles.sample_clamp_indirect = 6; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Punchy'; S.view_settings.exposure = .34
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA' if S.render.film_transparent else 'RGB'; n = SET + ('_' + STATE if STATE else '') + ('_' + VIEW if VIEW else ''); r.filepath = f'{OUT}/{n}.png'; bpy.context.view_layer.update()
J = {}
for k, (x, y, z, w, h) in BOX.items():
    a = world_to_camera_view(S, S.camera, Vector((x - w / 2, y, z + h / 2))); b = world_to_camera_view(S, S.camera, Vector((x + w / 2, y, z - h / 2))); J[k] = [round(a.x, 5), round(1 - a.y, 5), round(b.x - a.x, 5), round(a.y - b.y, 5)]
json.dump(J, open(f'{OUT}/{n}.json', 'w')); 
if STATE.startswith('cut') and STATE != 'cut': q = J[f'i{STATE[3:]}']; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = q[0] - .02, q[0] + q[2] + .02, 1 - q[1] - q[3] - .06, 1 - q[1] + .03
bpy.ops.render.render(write_still=True); print('done', n, len(J), 'places')
