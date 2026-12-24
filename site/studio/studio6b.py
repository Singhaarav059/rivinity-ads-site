# read by studio6.py: the sets of the nine other pages. Same room, light and lens. Places are recorded for the words and controls.
VAN = os.path.normpath(os.path.expanduser('~/Documents/Codex/2026-10-23/https-www-fynd-com-https-www/work/decommerce/site/film/studio/van.blend'))


def rbox(size, loc, m, bevel=.004, seg=3, rot=(0, 0, 0)):                     # a box turned about its own middle
    o = box(size, (0, 0, 0), m, bevel, seg); o.location = loc; o.rotation_euler = rot; return o


def ball(r, loc, m, sq=1.):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r, location=loc); o = bpy.context.object; o.scale.z = sq; o.data.materials.append(m); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o


def prism(prof, w, loc, m, bevel=.004):                                        # an outline in x and z, pushed back in y
    n = len(prof); me = bpy.data.meshes.new('prism'); me.from_pydata([(x, y, z) for y in (-w / 2, w / 2) for x, z in prof], [], [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]); me.update(); o = bpy.data.objects.new('prism', me); S.collection.objects.link(o); o.location = loc; me.materials.append(m)
    if bevel: k = o.modifiers.new('b', 'BEVEL'); k.width = bevel; k.segments = 3; k.limit_method = 'ANGLE'; k.angle_limit = .5
    return o


def van(loc, size, rz=0.):
    if not os.path.exists(VAN): print('missing van'); return
    with bpy.data.libraries.load(VAN) as (a, b): b.objects = [n for n in a.objects]
    k = size / 4.3; e = bpy.data.objects.new('vanroot', None); S.collection.objects.link(e); e.location = loc; e.scale = (k,) * 3; e.rotation_euler = (0, 0, rz)
    for o in b.objects:
        if o.type != 'MESH' or o.is_shadow_catcher: continue
        S.collection.objects.link(o); m = o.matrix_basis.copy(); o.parent = e; o.matrix_parent_inverse.identity(); o.matrix_basis = m


def stack(x, y, z, n, r=.024):
    for i in range(n): cyl(r, r * .19, (x + random.uniform(-.0008, .0008), y + random.uniform(-.0008, .0008), z + r * .1 + i * r * .2), BRASS(), (0, 0, 0), r * .035, 48)


def jar(x, y, z, r, h, m, lid=None, neck=0.):
    cyl(r, h, (x, y, z + h / 2), m, (0, 0, 0), min(r * .28, .010)); top = z + h
    if neck: cyl(r * .42, neck, (x, y, top + neck / 2), m, (0, 0, 0), .002); top += neck * .55
    if lid: cyl(r * (1.02 if not neck else .55), r * .55 if not neck else neck * 1.5, (x, y, top + (r * .275 if not neck else neck * .75)), lid, (0, 0, 0), .003)
    return top


def bin1(x, y, z, w, h, d, m):
    box((w, .006, h * .62), (x, y - d / 2, z + h * .31), m, .002); [box((.006, d, h), (x + s * (w / 2 - .003), y, z + h / 2), m, .002) for s in (-1, 1)]; box((w, .006, h), (x, y + d / 2, z + h / 2), m, .002); box((w, d, .006), (x, y, z + .004), m, 0)


NAVY, OAT, RUST, SAGE, ROSE, SKY, PINE = (lambda: KNIT('navy', (.16, .20, .30))), (lambda: KNIT('oat', (.86, .78, .64))), (lambda: KNIT('rust', (.62, .30, .20))), (lambda: KNIT('sage', (.46, .54, .42))), (lambda: KNIT('rose', (.92, .56, .52))), (lambda: KNIT('sky', (.60, .70, .78))), (lambda: KNIT('pine', (.10, .26, .18)))


def garment(f, x, y, z, h, turn=0.):                                          # a photographed piece on its hanger, as thin cloth in the room: it takes the light and throws a shadow
    from array import array
    P = os.path.normpath(os.path.expanduser(f'~/Documents/Codex/2026-10-23/https-www-fynd-com-https-www/work/decommerce/site/film/studio/crop/{f}.png')); m, N, L, b = principled('g_' + f); im = bpy.data.images.load(P, check_existing=True); w = h * im.size[0] / im.size[1]
    if N is not None: i = N.new('ShaderNodeTexImage'); i.image = im; g = N.new('ShaderNodeGamma'); g.inputs['Gamma'].default_value = 1.28; L.new(i.outputs['Color'], g.inputs['Color']); L.new(g.outputs['Color'], b.inputs['Base Color']); L.new(i.outputs['Alpha'], b.inputs['Alpha']); b.inputs['Roughness'].default_value = .9
    n = 24; V = [(w * (u / n - .5), -math.sin(math.pi * u / n) * .035 - math.sin(u * 1.1 + v * .5) * .0035, -h * v / n) for v in range(n + 1) for u in range(n + 1)]; F = [(v * (n + 1) + u, (v + 1) * (n + 1) + u, (v + 1) * (n + 1) + u + 1, v * (n + 1) + u + 1) for v in range(n) for u in range(n)]
    me = bpy.data.meshes.new('garment'); me.from_pydata(V, [], F); uv = me.uv_layers.new(); [setattr(uv.data[k], 'uv', ((me.loops[k].vertex_index % (n + 1)) / n, 1 - (me.loops[k].vertex_index // (n + 1)) / n)) for k in range(len(me.loops))]; [setattr(p, 'use_smooth', True) for p in me.polygons]; me.update(); o = bpy.data.objects.new('garment', me); S.collection.objects.link(o); o.location = (x, y, z + .012); o.rotation_euler = (0, 0, turn); me.materials.append(m); return o


# ---------------------------------------------------------------- all twelve products, one shelf
def wall():
    room((.66, .67, .56), .30, 'floor'); X, cw, ch, t, d = .655, .385, .375, .022, .30; w, h = 4 * cw + 5 * t, 3 * ch + 4 * t; z0 = .30 + .055; y = -d / 2 - .01
    box((w, .012, h), (X, -.012, z0 + h / 2), OAKD(), 0); [box((t, d, h), (X - w / 2 + t / 2 + i * (cw + t), y, z0 + h / 2), OAKV(), .002) for i in range(5)]; [box((w, d + .004, t), (X, y, z0 + t / 2 + i * (ch + t)), OAK(), .002) for i in range(4)]; box((w - .04, d - .06, .055), (X, y + .02, .3275), OAKD(), .002)
    P = []
    for r in range(3):
        for c in range(4):
            x, z = X - w / 2 + t + cw / 2 + c * (cw + t), z0 + t + (2 - r) * (ch + t); i = r * 4 + c; rec(f'c{i}', x, -d - .01, z + ch / 2, cw, ch); label(x, -d - .022, z + .004, .30, .052, f'l{i}'); P.append((x, z + .012))
    y = -.17
    x, z = P[0]; screen(x, z + .155, .118, .235, y, .006, .012, 'phone', corner=.016); rbox((.10, .06, .012), (x, y, z + .010), INK(), .003)
    x, z = P[1]; bin1(x, y, z, .24, .13, .16, OAK()); [stack(x - .075 + q * .075, y, z + .01, n, .030) for q, n in enumerate((30, 22, 11))]
    x, z = P[2]; cyl(.118, .045, (x, y, z + .150), FOREST(), (math.pi / 2, 0, 0), .010); cyl(.108, .006, (x, y - .024, z + .150), PAPER(), (math.pi / 2, 0, 0), .001); ring(.111, .007, (x, y - .025, z + .150), BRASS()); [rbox((.004, .003, .018 if q % 3 == 0 else .010), (x + math.sin(q * math.pi / 6) * .092, y - .028, z + .150 + math.cos(q * math.pi / 6) * .092), INK(), 0, 1, (0, q * math.pi / 6, 0)) for q in range(12)]; rbox((.007, .003, .062), (x + math.sin(2.1) * .028, y - .030, z + .150 + math.cos(2.1) * .028), INK(), 0, 1, (0, 2.1, 0)); rbox((.005, .003, .088), (x, y - .031, z + .192), INK(), 0, 1); cyl(.007, .006, (x, y - .032, z + .150), BRASS(), (math.pi / 2, 0, 0), .001); [rbox((.022, .05, .05), (x + s * .062, y, z + .024), FOREST(), .004) for s in (-1, 1)]
    x, z = P[3]; [carton(.115, .15, .088, (x + q * .119, y, z), random.uniform(-.02, .02), q == 0) for q in (-1, 0, 1)]; [carton(.115, .15, .088, (x + q, y, z + .0885), random.uniform(-.03, .03), q > 0) for q in (-.062, .060)]; carton(.115, .15, .072, (x - .01, y, z + .177), .05)
    x, z = P[4]; screen(x - .02, z + .175, .235, .150, y, .007, .014, 'till'); box((.016, .016, .09), (x - .02, y + .012, z + .05), STEEL(), .004); box((.10, .08, .008), (x - .02, y + .01, z + .006), STEEL(), .003); box((.052, .020, .098), (x + .135, y - .05, z + .050), INK(), .007, 5); box((.040, .002, .034), (x + .135, y - .061, z + .076), WHITE(), .002)
    x, z = P[5]; bin1(x, y, z, .23, .105, .17, OAKV()); [rbox((.205, .0022, .135 + (q % 3) * .012), (x + (q % 3 - 1) * .003, y + .066 - q * .012, z + .085 + (q % 3) * .006), PAPER(), .0008, 1, (-.05, 0, 0)) for q in range(11)]; [rbox((.05, .003, .026), (x - .070 + q * .046, y + .062 - q * .030, z + .172 + (q % 2) * .010), (FOREST, BRASS, lambda: plain('clay', (.36, .13, .07), .6), FOREST)[q](), .001, 1) for q in range(4)]
    x, z = P[6]; folded((x, y, z), .235, [ROSE(), OAT(), NAVY(), SAGE(), RUST()], 5, .22, .043)
    x, z = P[7]; paperbag((x - .045, y, z), .15, .10, .19, plain('bagg', (.022, .072, .050), .7, bump=.2)); rbox((.056, .075, .030), (x + .105, y - .02, z + .125), INK(), .010, 5, (.35, 0, .3)); rbox((.034, .034, .11), (x + .105, y + .008, z + .060), INK(), .012, 5, (.12, 0, .3)); rbox((.042, .004, .018), (x + .094, y - .057, z + .137), plain('glass', (.35, .02, .02), .08, coat=1.), .001, 1, (.35, 0, .3))
    x, z = P[8]; cyl(.092, .016, (x, y, z + .008), OAKD(), (0, 0, 0), .004); ball(.080, (x, y, z + .020), BRASS(), .92); box((.30, .012, .06), (x, y, z - .03), OAKD(), 0) if 0 else None; cyl(.010, .024, (x, y, z + .104), BRASS()); ball(.013, (x, y, z + .118), BRASS())
    x, z = P[9]; bin1(x, y, z, .27, .15, .20, plain('bin1', (.30, .37, .30), .6, bump=.15)); folded((x - .062, y, z + .02), .108, [NAVY(), OAT()], 5, .17, .032); folded((x + .062, y, z + .02), .108, [RUST(), SAGE()], 4, .17, .032)
    x, z = P[10]; van((x, y, z), .30, math.radians(-14))
    x, z = P[11]; box((.21, .15, .06), (x, y, z + .034), CREAM(), .014, 8); cyl(.082, .035, (x, y - .02, z + .135), CREAM(), (math.pi / 2, 0, 0), .008); cyl(.072, .004, (x, y - .040, z + .135), PAPER(), (math.pi / 2, 0, 0), .001); ring(.075, .004, (x, y - .040, z + .135), BRASS()); rbox((.004, .003, .058), (x - .012, y - .044, z + .155), plain('needle', (.35, .10, .06), .5), 0, 1, (0, -.5, 0)); box((.024, .024, .05), (x, y, z + .232), STEEL(), .003); box((.22, .14, .008), (x, y, z + .258), STEEL(), .003); carton(.13, .10, .062, (x, y, z + .262), .1, True)
    prop('potted_plant_04', (-.32, -.30, .30), .50, .4)


# ---------------------------------------------------------------- one table, dressed for five trades
def shelf(z, a=.22, b=1.50):
    box((b - a, .24, .030), ((a + b) / 2, -.125, z), OAK(), .004); [box((.020, .20, .13), (x, -.105, z - .08), BRASS(), .004) if 0 else tube([(x, -.01, z - .15), (x, -.02, z - .05), (x, -.20, z - .018)], .008, BRASS()) for x in (a + .14, b - .14)]; return z + .015


def trades():
    room({'fashion': (.70, .57, .51), 'beauty': (.72, .62, .57), 'electronics': (.55, .61, .65), 'grocery': (.58, .64, .50), 'wholesale': (.70, .63, .50)}[STATE], .46); Z = .46; y = -.32
    if STATE == 'fashion':
        folded((.12, y, Z), .30, [NAVY(), OAT(), SAGE(), RUST()], 5, .27, .058); folded((.52, y, Z), .30, [ROSE(), SKY()], 3, .27, .058)
        z = .46 + .80; tube([(.62, -.16, z + .28), (1.1, -.16, z + .28), (1.52, -.16, z + .28)], .010, BRASS()); [box((.018, .16, .018), (q, -.08, z + .28), BRASS(), .005) for q in (.70, 1.46)]
        for q in range(4):                                               # a rail of hung knits, seen from the side of the shoulders
            x = .74 + q * .200; garment(('f_denim', 'f_polo', 'f_trench', 'f_olive')[q], x, -.165, z + .28, (.44, .44, .56, .46)[q], (-.10, .06, -.05, .09)[q])
        paperbag((1.34, y, Z), .22, .13, .24, plain('bagg', (.022, .072, .050), .7, bump=.2)); box((.33, .22, .115), (.93, y, Z + .058), plain('shoe', (.62, .55, .42), .7, bump=.2), .004); box((.337, .227, .035), (.93, y, Z + .118), INK(), .004)
        prop('ceramic_vase_01', (-.18, -.25, Z), .26)
    if STATE == 'beauty':
        am, fr, wh, cl = plain('amber', (.20, .065, .015), .12, coat=1.), plain('frost', (.55, .60, .54), .35, coat=.3), plain('milk', (.72, .69, .62), .28, coat=.5), plain('clay', (.45, .20, .13), .4, coat=.3); mb = pbr('marble', 'marble_01', .9, (1.02, .99, .94), mono=.6, nor=.1, rough=.22, gain=1.2)
        box((.86, .36, .032), (.52, y, Z + .017), mb, .006, 4); box((.42, .28, .15), (1.20, y + .03, Z + .076), mb, .006, 4); z = Z + .034
        for q, (x, yy, r, h, m, lid, nk) in enumerate(((.18, -.27, .052, .20, am, INK(), .05), (.31, -.38, .040, .13, am, INK(), .045), (.45, -.28, .046, .24, wh, BRASS(), .04), (.565, -.39, .062, .055, fr, OAKV(), 0), (.70, -.28, .050, .17, fr, BRASS(), .045), (.83, -.38, .048, .062, wh, BRASS(), 0))): jar(x, yy, z, r, h, m, lid, nk)
        z = Z + .152; [jar(x, yy, z, r, h, m, lid, nk) for x, yy, r, h, m, lid, nk in ((1.08, -.27, .050, .21, cl, BRASS(), .045), (1.21, -.36, .066, .066, wh, OAKV(), 0), (1.33, -.26, .042, .15, am, INK(), .045))]
        for q, c in enumerate(((.45, .06, .06), (.60, .22, .18), (.50, .12, .16))): x = .24 + q * .075; yy = -.47; cyl(.0145, .046, (x, yy, Z + .058), BRASS(), (0, 0, 0), .002); cyl(.017, .036, (x, yy, Z + .052), INK(), (0, 0, 0), .002); cyl(.0108, .034, (x, yy, Z + .097), plain(f'lip{q}', c, .35, coat=.3), (0, 0, 0), .003)
        prop('potted_plant_02', (1.47, -.24, Z), .38, .6); folded((-.10, y, Z), .22, [OAT()], 2, .22, .045); z = shelf(1.20)
        for q, (x, r_, h, m, lid, nk) in enumerate(((.34, .045, .16, wh, BRASS(), .04), (.45, .045, .16, wh, BRASS(), .04), (.56, .045, .16, wh, BRASS(), .04), (.72, .058, .058, fr, OAKV(), 0), (.85, .058, .058, fr, OAKV(), 0), (.98, .046, .19, am, INK(), .05), (1.09, .046, .19, am, INK(), .05), (1.20, .046, .19, am, INK(), .05), (1.36, .055, .10, cl, BRASS(), 0))): jar(x, -.13, z, r_, h, m, lid, nk)
        [jar(x, -.13, z + .062 + .032, .058, .058, fr, OAKV(), 0) for x in (.785,)]
    if STATE == 'electronics':
        rbox((.50, .34, .012), (.42, -.38, Z + .008), STEEL(), .005, 5); rbox((.44, .15, .003), (.42, -.33, Z + .0155), INK(), .001, 1); rbox((.50, .012, .335), (.42, -.205, Z + .178), STEEL(), .005, 5, (-.20, 0, 0)); rbox((.478, .003, .310), (.42, -.2125, Z + .178), WHITE(), .002, 1, (-.20, 0, 0)); rec('lap', .42, -.21, Z + .178, .478, .304)
        screen(.86, Z + .135, .115, .235, -.36, .006, .012, 'ph', corner=.016); rbox((.10, .07, .012), (.86, -.35, Z + .010), INK(), .003)
        cyl(.075, .25, (1.08, -.30, Z + .125), KNIT('char', (.20, .21, .21)), (0, 0, 0), .018); cyl(.0745, .012, (1.08, -.30, Z + .252), INK(), (0, 0, 0), .004); cyl(.022, .006, (1.08, -.30, Z + .259), BRASS(), (0, 0, 0), .001)
        x, z = 1.36, Z; cyl(.060, .012, (x, -.30, z + .006), INK()); cyl(.008, .34, (x, -.30, z + .17), BRASS()); tube([(x - .085, -.31, z + .20), (x - .088, -.31, z + .29), (x, -.31, z + .372), (x + .088, -.31, z + .29), (x + .085, -.31, z + .20)], .0095, CREAM()); [(cyl(.044, .034, (x + s * .080, -.31, z + .185), CREAM(), (0, math.pi / 2, 0), .010), cyl(.040, .024, (x + s * .058, -.31, z + .185), INK(), (0, math.pi / 2, 0), .010)) for s in (-1, 1)]
        carton(.30, .22, .13, (-.06, -.28, Z), .08, True); prop('potted_plant_04', (1.56, -.18, Z), .26, .4); z = shelf(1.20)
        [(box((.13, .15, .20), (x, -.13, z + .101), CREAM() if q % 2 else INK(), .004), box((.062, .001, .10), (x, -.2065, z + .115), KRAFT() if q % 2 else CREAM(), 0)) for q, x in enumerate((.32, .46, .60))]
        for x in (.78, .93): cyl(.040, .008, (x, -.13, z + .004), INK()); cyl(.007, .10, (x, -.13, z + .055), STEEL()); rbox((.070, .016, .082), (x, -.145, z + .135), INK(), .012, 6); rbox((.058, .002, .068), (x, -.1545, z + .135), WHITE(), .008); [rbox((.044, .006, .050), (x, -.138, z + .135 + s * .064), KNIT('oat', (.86, .78, .64)), .003, 3) for s in (-1, 1)]
        rbox((.20, .10, .130), (1.12, -.13, z + .066), INK(), .012, 6); cyl(.050, .07, (1.12, -.205, z + .066), INK(), (math.pi / 2, 0, 0), .006); cyl(.036, .004, (1.12, -.242, z + .066), plain('lens', (.03, .05, .09), .05, coat=1.), (math.pi / 2, 0, 0), .001); ring(.044, .004, (1.12, -.241, z + .066), STEEL()); box((.06, .05, .024), (1.12, -.13, z + .142), INK(), .004); cyl(.055, .15, (1.34, -.13, z + .075), KNIT('sage', (.46, .54, .42)), (0, 0, 0), .016)
    if STATE == 'grocery':
        prop('wicker_basket_01', (.16, y, Z), .50, 0.); [prop(n, (-.02 + (i % 5) * .088, -.38 + (i // 5) * .11, Z + .095 + (i % 2) * .018), s, i * 1.7) for i, (n, s) in enumerate((('food_apple_01', .09), ('lemon', .085), ('food_avocado_01', .11), ('food_apple_01', .09), ('food_lime_01', .075), ('food_pears_asian_01', .10), ('food_apple_01', .09), ('lemon', .085), ('food_lime_01', .078), ('sweet_potato', .16)))]
        bin1(.66, y, Z, .36, .17, .26, OAK()); [prop(n, (.55 + (i % 4) * .075, -.38 + (i // 4) * .11, Z + .10 + (i % 2) * .015), s, i * 2.1) for i, (n, s) in enumerate((('yellow_onion', .09), ('sweet_potato', .16), ('yellow_onion', .085), ('yellow_onion', .09), ('sweet_potato', .17), ('yellow_onion', .09), ('sweet_potato', .15), ('yellow_onion', .085)))]
        gl, ml = plain('oil', (.30, .20, .02), .08, coat=1.), plain('milk', (.72, .69, .62), .2, coat=.6); jar(.93, -.28, Z, .045, .25, gl, INK(), .06); jar(1.05, -.36, Z, .042, .20, ml, FOREST(), .04)
        paperbag((1.29, -.30, Z), .29, .17, .37, KRAFT()); [prop(n, (1.29 + dx, -.30 + dy, Z + .30), s, dx * 9) for n, dx, dy, s in (('food_apple_01', -.075, -.02, .09), ('lemon', .055, -.04, .09), ('food_avocado_01', 0, .03, .12), ('sweet_potato', .08, .03, .17), ('food_lime_01', -.02, -.05, .08))]
        prop('food_apple_01', (.42, -.50, Z), .088, .7); prop('lemon', (1.08, -.52, Z), .085, .2); z = shelf(1.20)
        for q, (x, c) in enumerate(((.33, (.50, .30, .10)), (.46, (.62, .52, .34)), (.59, (.36, .13, .06)), (.72, (.30, .34, .16)))): jar(x, -.13, z, .055, .155, plain(f'dry{q}', c, .35, coat=.8, bump=.6, scale=90), OAKV(), 0)
        bin1(1.0, -.13, z, .28, .12, .19, OAK()); [prop(n, (.90 + (i % 4) * .068, -.16 + (i // 4) * .07, z + .06), s, i * 1.9) for i, (n, s) in enumerate((('lemon', .08), ('food_lime_01', .072), ('lemon', .08), ('food_lime_01', .072), ('food_lime_01', .072), ('lemon', .08), ('food_lime_01', .072), ('lemon', .08)))]; jar(1.24, -.13, z, .042, .20, gl, INK(), .05); jar(1.36, -.13, z, .042, .20, gl, INK(), .05)
    if STATE == 'wholesale':
        bw, bh, bd = .235, .185, .26; [box((1.0, .30, .02), (.60, y, Z + .054), OAKV(), .003)] + [box((.08, .30, .044), (.60 + q * .42, y, Z + .022), OAKV(), .003) for q in (-1, 0, 1)]
        [carton(bw - .004, bd, bh - .002, (.24 + c * .24, y, Z + .064 + r * bh), random.uniform(-.008, .008), (c + r) % 2 == 0) for r in range(4) for c in range(4) if c + r < 5 and not (r == 3 and c < 1)]
        box((.30, .014, .40), (1.35, -.12, Z + .205), OAK(), .004); box((.255, .004, .335), (1.35, -.130, Z + .19), PAPER(), .001); box((.09, .012, .03), (1.35, -.134, Z + .375), STEEL(), .004); rec('note', 1.35, -.134, Z + .19, .255, .335); prop('medical_tape', (1.18, -.42, Z), .11, .3); carton(.24, .20, .13, (-.10, -.30, Z), .12, True); carton(.17, .15, .10, (-.09, -.30, Z + .13), -.15)


# ---------------------------------------------------------------- the switchboard: twenty-six modules
ROWS = (5, 7, 8, 6)
def switches():
    room((.43, .49, .42), .30, 'floor'); on = STATE == 'on'; X, w, pw = .625, 1.80, .2135; z0, h, rh = .565, 1.12, .262
    box((w, .035, h), (X, -.018, z0 + h / 2), OAK(), .008, 4); box((w - .05, .006, h - .05), (X, -.037, z0 + h / 2), pbr('felt', 'knit', 9, (.030, .072, .052), mono=1., nor=.5, rough=.95), .002); [cyl(.009, .006, (X + sx * (w / 2 - .0125), -.038, z0 + h / 2 + sz * (h / 2 - .0125)), BRASS(), (math.pi / 2, 0, 0), .001, 24) for sx in (-1, 1) for sz in (-1, 1)]
    k = 0; lit, dim = plain('lit', (1, .74, .32), .3, emit=5.), plain('dim', (.10, .07, .04), .25, coat=1.)
    for r, n in enumerate(ROWS):
        z = z0 + h - .035 - rh * (r + .5) - .012
        for c in range(n):
            x = X - w / 2 + .055 + pw * (c + .5) - .0; label(x, -.044, z - .052, .190, .072, f'l{k}'); rec(f'c{k}', x, -.05, z, pw, rh)
            cyl(.030, .010, (x - .022, -.045, z + .052), BRASS(), (math.pi / 2, 0, 0), .003, 48); cyl(.014, .014, (x - .022, -.052, z + .052), BRASS(), (math.pi / 2, 0, 0), .003, 32); a = math.radians(38 if on else -38); L = .058
            cyl(.0060, L, (x - .022, -.055 - math.cos(a) * L / 2, z + .052 + math.sin(a) * L / 2), STEEL(), (math.pi / 2 - a, 0, 0), .002, 32, .0095); ball(.0118, (x - .022, -.055 - math.cos(a) * L, z + .052 + math.sin(a) * L), STEEL())
            cyl(.0125, .008, (x + .045, -.044, z + .052), BRASS(), (math.pi / 2, 0, 0), .002, 32); ball(.0088, (x + .045, -.049, z + .052), lit if on else dim); k += 1
    prop('potted_plant_04', (-.45, -.34, .30), .44, .4)


# ---------------------------------------------------------------- business models in wooden blocks: who sells, who holds stock, who delivers, who is paid
def blocks():
    room((.70, .65, .54), .46); Z = .46; F, C, N, Y, T = plain('bf', (.055, .135, .095), .55, bump=.15), plain('bc', (.66, .60, .48), .55, bump=.15), plain('bn', (.085, .115, .19), .55, bump=.15), plain('by', (.50, .32, .10), .55, bump=.15), plain('bt', (.40, .165, .095), .55, bump=.15); X = [-.02, .39, .80, 1.21]
    HC = [.25, .36, .47, .58]
    for i, x in enumerate(X): box((.378, .40, HC[i]), (x, -.30, Z + HC[i] / 2), CREAM(), .006, 4); box((.392, .414, .024), (x, -.30, Z + HC[i] + .012), OAKV(), .004); label(x, -.506, Z + HC[i] - .095, .332, .140, f'l{i}'); rec(f'p{i}', x, -.33, Z + HC[i] + .2, .40, .36)
    TOP = {round(x, 2): Z + HC[i] + .024 for i, x in enumerate(X)}; K = 1.42; near = lambda x: min(TOP.items(), key=lambda q: abs(q[0] - x))[1]; z = 0; P = lambda x, dx, dy=0.: (x + dx, -.33 + dy)
    def shop(x, y, w, h, m, aw):
        z = near(x); d = w * .8; box((w, d, h), (x, y, z + h / 2), m, .005, 4); box((w * 1.05, d * 1.05, h * .07), (x, y, z + h * 1.02), OAKV(), .003); n = 6; [rbox((w * 1.02 / n - .0008, .055, .007), (x - w * .51 + (q + .5) * w * 1.02 / n, y - d / 2 - .022, z + h * .66), aw if q % 2 else C, .002, 2, (.55, 0, 0)) for q in range(n)]; box((w * .24, .006, h * .46), (x + w * .24, y - d / 2 - .002, z + h * .23), OAKD(), .001, 1); box((w * .42, .006, h * .32), (x - w * .16, y - d / 2 - .002, z + h * .34), plain('pane', (.75, .62, .40), .3, emit=.5), .001, 1)
    def store(x, y, w, h, m, door=1):
        z = near(x); d = w * .7; box((w, d, h), (x, y, z + h / 2), m, .005, 4); prism([(-w * .54, 0), (w * .54, 0), (0, h * .42)], d * 1.06, (x, y, z + h), OAKV(), .003); [box((w * .5, .006, h * .075), (x, y - d / 2 - .002, z + h * (.08 + q * .105)), C, .001, 1) for q in range(6)]
    def person(x, y, m, s=1., parcel=False):
        z = near(x); cyl(.030 * s, .105 * s, (x, y, z + .0525 * s), m, (0, 0, 0), .006, 64, .018 * s); ball(.0245 * s, (x, y, z + .122 * s), OAKV())
        if parcel: carton(.052 * s, .045 * s, .040 * s, (x + .050 * s, y - .02, z), .2)
    a, b, c, d = X
    if STATE == 'd2c': shop(a, -.33, .29, .34, F, F); store(b, -.32, .30, .22, C); van((c, -.33, near(c)), .34, math.radians(-12)); [stack(d + q, -.33 + v, near(d), 30, .044) for q, v in ((-.04, 0), (.045, .02))]
    if STATE == 'dark-store': shop(a, -.33, .29, .34, F, F); store(b - .088, -.27, .168, .20, N); store(b + .088, -.37, .168, .16, N); [person(c + q, -.33 + v, Y, 1.75, True) for q, v in ((-.10, .04), (.06, -.05))]; [stack(d + q, -.33 + v, near(d), 30, .044) for q, v in ((-.04, 0), (.045, .02))]
    if STATE == 'multi-seller': shop(a - .115, -.25, .135, .24, T, T); shop(a, -.38, .135, .19, N, N); shop(a + .115, -.25, .135, .28, Y, Y); shop(b - .095, -.33, .155, .24, T, T); store(b + .085, -.34, .175, .18, N); [person(c + q, -.33 + v, F, 1.55, True) for q, v in ((-.13, .06), (-.03, -.07), (.09, .05))]; [stack(d + q, -.33 + v, near(d), round(n * 1.15), .036) for q, v, n in ((-.10, .03, 24), (-.03, -.04, 18), (.04, .03, 21), (.11, -.03, 7))]
    if STATE == 'multi-vendor': [shop(a + q, -.33 + v, .122, h, m, m) for q, v, h, m in ((-.125, .06, .25, T), (-.050, -.07, .19, N), (.045, .06, .33, F), (.120, -.06, .17, Y))]; [carton(.108, .10, .092, (b + q, -.33 + v, near(b) + u), q, True) for q, v, u in ((-.105, 0, 0), (0, .01, 0), (.105, 0, 0), (-.05, 0, .0925), (.055, .01, .0925), (0, 0, .185))]; van((c + .02, -.25, near(c)), .27, math.radians(-12)); person(c - .09, -.43, T, 1.6, True); [stack(d + q, -.33 + v, near(d), round(n * 1.15), .034) for q, v, n in ((-.12, .03, 26), (-.055, -.04, 17), (.01, .03, 29), (.075, -.03, 14), (.135, .02, 7))]
    if STATE == 'multi-warehouse': [shop(a + q, -.33 + v, .14, h, m, m) for q, v, h, m in ((-.115, .06, .26, F), (.0, -.07, .18, N), (.115, .06, .32, T))]; [store(b + q, -.33 + v, .162, h, m) for q, v, h, m in ((-.105, .06, .21, F), (.105, .06, .24, T), (0, -.08, .15, C))]; van((c + .04, -.22, near(c)), .27, math.radians(-12)); van((c - .04, -.42, near(c)), .27, math.radians(-12)); [stack(d + q, -.33 + v, near(d), round(n * 1.2), .040) for q, v, n in ((-.09, .02, 22), (0, -.04, 22), (.09, .02, 22))]


# ---------------------------------------------------------------- what you own: four binders on the shelf
def binders():
    room((.72, .56, .49), .46); Z = .46; K = [(.018, .062, .043), (.070, .095, .16), (.36, .15, .085), (.46, .32, .13)]
    for i in range(4):
        x = .22 + i * .272; w, h, d = .238, .66, .30; rec(f'c{i}', x, -.455, Z + h / 2, w + .004, h + .004)
        rec(f'l{i}', x, -.4690, Z + .43, .175, .23)
        if STATE == 'empty': continue
        M = plain(f'cl{i}', K[i], .75, bump=.5, scale=700); box((w, .008, h), (x, -.155 - d, Z + h / 2), M, .004, 4); [box((.008, d, h), (x + s * (w / 2 - .004), -.155 - d / 2, Z + h / 2), M, .003, 3) for s in (-1, 1)]; box((w - .03, d - .03, h - .035), (x, -.155 - d / 2, Z + h / 2 - .008), PAPER(), .002, 1)
        label(x, -.155 - d - .008, Z + .43, .175, .23); cyl(.026, .010, (x, -.155 - d - .008, Z + .135), BRASS(), (math.pi / 2, 0, 0), .003, 64); cyl(.017, .012, (x, -.155 - d - .010, Z + .135), INK(), (math.pi / 2, 0, 0), .001, 64)
    for x in (.075, 1.183): box((.024, .30, .13), (x, -.30, Z + .065), OAKV(), .004); box((.10, .30, .014), (x + (-.04 if x < .5 else .04), -.30, Z + .007), OAKV(), .003)
    prop('potted_plant_02', (1.46, -.25, Z), .42, .5); prop('ceramic_vase_01', (-.12, -.26, Z), .26)


# ---------------------------------------------------------------- the studio wall: the founder and four figures
def studio():
    room((.60, .64, .55), .46); Z = .46
    def frame(x, z, w, h, n, m):
        t = .020; [box(s, l, m, .003) for s, l in (((w + 2 * t, .030, t), (x, -.018, z + h / 2 + t / 2)), ((w + 2 * t, .030, t), (x, -.018, z - h / 2 - t / 2)), ((t, .030, h), (x - w / 2 - t / 2, -.018, z)), ((t, .030, h), (x + w / 2 + t / 2, -.018, z)))]; box((w, .006, h), (x, -.010, z), PAPER(), 0); rec(n, x, -.014, z, w, h)
    frame(.34, 1.245, .50, .64, 'who', OAKV()); [frame(.90 + (i % 2) * .42, 1.41 - (i // 2) * .335, .345, .265, f'n{i}', (OAKV, INK, INK, OAKV)[i]()) for i in range(4)]
    rbox((.44, .30, .012), (.56, -.38, Z + .008), STEEL(), .005, 5); rbox((.38, .13, .003), (.56, -.34, Z + .0155), INK(), .001, 1); rbox((.44, .012, .29), (.56, -.235, Z + .155), STEEL(), .005, 5, (-.20, 0, 0)); rbox((.418, .003, .268), (.56, -.2425, Z + .155), WHITE(), .002, 1, (-.20, 0, 0)); rec('lap', .56, -.24, Z + .155, .418, .262)
    folded((1.03, -.34, Z), .24, [NAVY(), OAT(), SAGE()], 3, .22, .045); cyl(.040, .085, (.18, -.42, Z + .043), CREAM(), (0, 0, 0), .005); cyl(.035, .003, (.18, -.42, Z + .083), plain('tea', (.10, .04, .015), .15, coat=1.), (0, 0, 0), 0); ring(.024, .006, (.222, -.42, Z + .046), CREAM()); prop('potted_plant_02', (1.40, -.25, Z), .36, .5); carton(.20, .18, .12, (-.10, -.30, Z), .15, True)


# ---------------------------------------------------------------- the demo: a clipboard with the plan for the day
def agenda():
    room((.68, .60, .47), .46); Z = .46; x, z, w, h = .78, 1.185, .72, .98; box((w + .06, .020, h + .08), (x, -.012, z), OAKV(), .010, 5); box((w, .006, h), (x, -.026, z - .012), PAPER(), .001, 1); rec('paper', x, -.031, z - .012, w, h)
    box((.20, .022, .05), (x, -.036, z + h / 2 + .018), BRASS(), .008, 5); cyl(.013, .19, (x, -.050, z + h / 2 + .004), BRASS(), (0, math.pi / 2, 0), .003); ring(.018, .005, (x, -.034, z + h / 2 + .058), BRASS())
    cyl(.040, .085, (.14, -.40, Z + .043), CREAM(), (0, 0, 0), .005); cyl(.035, .003, (.14, -.40, Z + .083), plain('tea', (.10, .04, .015), .15, coat=1.), (0, 0, 0), 0); ring(.024, .006, (.182, -.40, Z + .046), CREAM()); carton(.30, .24, .16, (1.36, -.28, Z), -.1, True); carton(.20, .18, .11, (1.35, -.28, Z + .16), .14); prop('potted_plant_02', (-.14, -.26, Z), .34, .5); [cyl(.006, .20, (.62 + q * .035, -.44, Z + .007), (FOREST(), BRASS())[q], (0, math.pi / 2, .14), .001, 24) for q in (0, 1)]


# ---------------------------------------------------------------- the assistant: a split-flap board that turns to the answer
def flap():
    room((.66, .62, .55), .46); Z = .46; x, z, w, h = .70, 1.20, 1.66, .74; box((w + .07, .10, h + .07), (x, -.052, z), INK(), .018, 6); box((w, .012, h), (x, -.100, z), plain('well', (.010, .012, .011), .7), .004); rec('board', x, -.107, z, w, h)
    [cyl(.010, .012, (x + sx * (w / 2 + .017), -.104, z + sz * (h / 2 + .017)), BRASS(), (math.pi / 2, 0, 0), .002, 32) for sx in (-1, 1) for sz in (-1, 1)]; box((.42, .014, .046), (x, -.106, z - h / 2 - .017), BRASS(), .003) if 0 else None
    cyl(.052, .012, (.12, -.40, Z + .006), OAKD()); cyl(.030, .030, (.12, -.40, Z + .026), BRASS(), (0, 0, 0), .006); cyl(.020, .016, (.12, -.40, Z + .046), FOREST(), (0, 0, 0), .005)
    box((.34, .25, .010), (.62, -.38, Z + .006), OAKV(), .003); [rbox((.27, .19, .0016), (.62 + q * .004, -.38 + q * .003, Z + .013 + q * .002), PAPER(), .0004, 1, (0, 0, .03 * q - .04)) for q in range(5)]; rbox((.012, .15, .012), (.80, -.38, Z + .020), FOREST(), .005, 4, (0, 0, .35))
    cyl(.040, .085, (1.08, -.40, Z + .043), CREAM(), (0, 0, 0), .005); cyl(.035, .003, (1.08, -.40, Z + .083), plain('tea', (.10, .04, .015), .15, coat=1.), (0, 0, 0), 0); ring(.024, .006, (1.122, -.40, Z + .046), CREAM()); prop('potted_plant_02', (1.44, -.25, Z), .34, .5)


# three trays: what it does at once, what waits for a signature, what it never does
def trays():
    room((.60, .635, .55), .46); Z = .46; c = S.camera; c.data.lens *= 1.32; c.data.shift_x = .132; c.data.shift_y = -.050
    for i in range(3):
        x = .18 + i * .50; w, d, h = .44, .32, .075; y = -.36; M = OAK(); [box(s, l, M, .004) for s, l in (((w, .014, h), (x, y - d / 2, Z + h / 2)), ((.014, d, h), (x - w / 2 + .007, y, Z + h / 2)), ((.014, d, h), (x + w / 2 - .007, y, Z + h / 2)), ((w, .014, h), (x, y + d / 2, Z + h / 2)), ((w, d, .012), (x, y, Z + .006)))]
        label(x, y - d / 2 - .010, Z + h / 2, .30, .052, f'l{i}'); T = (FOREST(), BRASS(), plain('clay2', (.36, .13, .07), .6))[i]
        for q in range(3): rbox((.385, .004, .56 - q * .012), (x + (q - 1) * .006, y + .075 + q * .020, Z + .30 - q * .006), PAPER(), .001, 1, (-.10, 0, (q - 1) * .012))
        rec(f'p{i}', x, y + .040, Z + .315, .372, .50); rbox((.030, .010, .034), (x + .13, y + .042, Z + .577), T, .003, 2, (-.10, 0, 0))
    prop('potted_plant_02', (1.50, -.16, Z), .30, .5) if 0 else None; cyl(.028, .060, (-.17, -.40, Z + .030), OAKD(), (0, 0, 0), .006); ball(.026, (-.17, -.40, Z + .078), OAKV()); cyl(.040, .008, (-.17, -.40, Z + .004), INK(), (0, 0, 0), .002)


# transport's own room: the van on the counter before it leaves
def depot():
    room((.68, .655, .58), .46); Z = .46; van((.70, -.31, Z), 1.02, math.radians(-9)); rec('van', .70, -.45, Z + .26, 1.02, .52); carton(.26, .20, .17, (.02, -.30, Z), .12, True); carton(.19, .17, .12, (.02, -.30, Z + .17), -.16); carton(.16, .15, .11, (1.44, -.36, Z), .2, True); prop('potted_plant_04', (-.24, -.18, Z), .26, .4)


def endless2():
    global STATE
    keep = STATE; STATE = 'empty'; endless(); STATE = keep; X, cw, ch, t, d = .72, .355, .355, .022, .33; w = 4 * cw + 5 * t; z0 = .37; y = -d / 2 - .01; Q = (4, 3, 0, 2, 0, 5, 0, 3, 6, 8, 10, 4); T = [KNIT('rose', (.92, .56, .52)), KNIT('rose2', (.86, .47, .44))]
    for i in range(12):
        x, z = X - w / 2 + t + cw / 2 + (i % 4) * (cw + t), z0 + t + (2 - i // 4) * (ch + t); random.seed(i); old = set(bpy.data.objects); folded((x, y - .02, z), .25, T, 5, .25, .052, 0., 99 if keep in ('', 'cut') else Q[i]); MOVE[i] = set(bpy.data.objects) - old


AT = {'depot': (.05, 1.35, .46, 1.05), 'b2b': (-.05, 1.40, .36, 1.22), 'clienteling': (.05, 1.45, .62, 1.56), 'wms': (-.05, 1.42, .42, 1.55), 'trades': (.10, 1.42, .46, 1.30), 'studio': (.10, 1.40, .50, 1.55), 'blocks': (-.20, 1.40, .50, 1.42), 'agenda': (.30, 1.25, .52, 1.66), 'flap': (-.10, 1.50, .62, 1.56), 'oms': (.02, 1.40, .50, 1.40)}
MORE = {'endless-aisle': endless2, 'flap': flap, 'trays': trays, 'depot': depot, 'wall': wall, 'trades': trades, 'switches': switches, 'blocks': blocks, 'binders': binders, 'studio': studio, 'agenda': agenda}
