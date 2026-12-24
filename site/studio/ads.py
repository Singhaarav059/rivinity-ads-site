# read by studio6.py: what belongs to an ad exchange, made in the same room, light and lens. Twelve objects, one per tool, and the sets that show them.
AD = os.path.normpath(HERE + '/../../public/media')
CLAY, LINEN, GREY, SAGEP, NIGHT = (lambda: plain('clayp', (.42, .15, .075), .5, coat=.2, bump=.05)), (lambda: plain('linenp', (.70, .63, .49), .6, bump=.08)), (lambda: plain('greyp', (.36, .345, .31), .7)), (lambda: plain('sagep', (.25, .34, .26), .55, coat=.1)), (lambda: plain('nightp', (.05, .09, .15), .45, coat=.2))
LEATH = lambda: plain('leath', (.20, .075, .030), .42, coat=.25, bump=.35, scale=260)


def grp(fn, loc, rot=(0, 0, 0), k=1.):                                      # build at the middle of the world, then stand it where it belongs
    old = set(bpy.data.objects); fn(); new = [o for o in bpy.data.objects if o not in old]; e = bpy.data.objects.new('grp', None); S.collection.objects.link(e)
    for o in new:
        if o.parent is None: o.parent = e
    e.location = loc; e.rotation_euler = rot; e.scale = (k,) * 3; return e


def poster(f, w, loc, rot=(0, 0, 0), t=.006, frame=None, glow=False):         # a printed ad: a thin board with the real creative on its face
    p = f'{AD}/{f}.webp'; im = bpy.data.images.load(p, check_existing=True); h = w * im.size[1] / im.size[0]; m, N, L, b = principled('ad_' + f + ('g' if glow else ''))
    if N is not None:
        i = N.new('ShaderNodeTexImage'); i.image = im; g = N.new('ShaderNodeGamma'); g.inputs['Gamma'].default_value = 1.9 if glow else 1.3; L.new(i.outputs['Color'], g.inputs['Color']); L.new(g.outputs['Color'], b.inputs['Emission Color' if glow else 'Base Color']); L.new(i.outputs['Alpha'], b.inputs['Alpha']); b.inputs['Roughness'].default_value = .55
        if glow: b.inputs['Base Color'].default_value = (.01, .01, .01, 1); b.inputs['Emission Strength'].default_value = 3.4
    def make():
        if frame: rbox((w + .016, t, h + .016), (0, 0, 0), frame, .003)
        else: slab(w * .995, h * .995, t, .012, (0, 0, 0), PAPER(), .001)
        me = bpy.data.meshes.new('face'); y = -t / 2 - .0012; me.from_pydata([(-w / 2, y, -h / 2), (w / 2, y, -h / 2), (w / 2, y, h / 2), (-w / 2, y, h / 2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[k], 'uv', q) for k, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.update(); o = bpy.data.objects.new('face', me); S.collection.objects.link(o); me.materials.append(m)
    e = grp(make, loc, rot); e['h'] = h; return e


def line(x, y, z, w, m=None, h=.007): return rbox((w, .002, h), (x + w / 2, y, z), m or GREY(), .0009, 2)
def tick(x, y, z, r, m=None, ink=None):                                     # a round check mark
    cyl(r, .012, (x, y, z), m or FOREST(), (math.pi / 2, 0, 0), .003, 64); k = r / .05; tube([(x - .022 * k, y - .009, z + .001 * k), (x - .007 * k, y - .009, z - .016 * k)], .0048 * k, ink or CREAM()); tube([(x - .007 * k, y - .009, z - .016 * k), (x + .024 * k, y - .009, z + .017 * k)], .0048 * k, ink or CREAM())


# ---------------------------------------------------------------- the twelve objects: about 28 cm across, stood on the ground, facing us
def ob_post():                                                              # campaign posting: a megaphone
    def horn():
        cyl(.118, .20, (0, 0, .10), LINEN(), (0, 0, 0), .003, 128, .034); cyl(.106, .006, (0, 0, -.001), CLAY(), (0, 0, 0), .001, 96); ring(.118, .009, (0, 0, 0), BRASS(), (0, 0, 0)); cyl(.044, .075, (0, 0, .236), FOREST(), (0, 0, 0), .008); cyl(.036, .02, (0, 0, .282), INK(), (0, 0, 0), .005); ball(.030, (0, 0, .010), BRASS(), .7)
        tube([(.0, .038, .20), (0, .100, .185), (0, .104, .235), (0, .042, .262)], .011, INK())
    grp(horn, (-.082, -.040, .138), (0, math.radians(72), math.radians(24)), .74); rbox((.13, .10, .016), (.045, .015, .009), OAK(), .005, 4); cyl(.008, .130, (.045, .015, .078), BRASS())
def ob_target():                                                            # targeting: a pin on its rings
    for r, h, m in ((.150, .014, LINEN()), (.106, .024, SAGEP()), (.060, .034, LINEN()), (.026, .042, CLAY())): cyl(r, h, (0, 0, h / 2), m, (0, 0, 0), .003, 128)
    ring(.150, .004, (0, 0, .013), BRASS(), (0, 0, 0)); cyl(.004, .115, (0, 0, .10), CLAY(), (0, 0, 0), .0, 64, .046); ball(.0535, (0, 0, .192), CLAY(), 1.); ball(.021, (-.006, -.040, .200), CREAM(), 1.)
def ob_check():                                                             # pre-flight: a clipboard with four checks
    def b():
        rbox((.205, .010, .275), (0, 0, .1375), OAK(), .008, 4); rbox((.178, .003, .235), (0, -.007, .126), PAPER(), .001, 1); rbox((.082, .014, .030), (0, -.008, .262), BRASS(), .006, 4); ring(.013, .004, (0, -.010, .283), BRASS())
        for i in range(4): z = .206 - i * .049; tick(-.058, -.012, z, .0165, FOREST() if i < 3 else BRASS()); line(-.028, -.010, z + .007, .094, INK(), .0075); line(-.028, -.010, z - .009, .064 + .012 * (i % 2), GREY(), .0055)
    grp(b, (0, .02, .0), (-.16, 0, 0)); rbox((.16, .055, .016), (0, .055, .008), OAKD(), .004)
def ob_report():                                                            # reports: four bars on a tray
    rbox((.27, .13, .018), (0, 0, .009), OAK(), .006, 4)
    for i, (h, m) in enumerate(((.075, SAGEP()), (.118, LINEN()), (.160, CLAY()), (.222, FOREST()))): rbox((.047, .060, h), (-.093 + i * .062, .010, .018 + h / 2), m, .006, 5)
    tube([(-.093, -.045, .125), (-.031, -.045, .160), (.031, -.045, .205), (.093, -.045, .275)], .0045, BRASS()); [ball(.0095, (-.093 + i * .062, -.045, z), BRASS()) for i, z in enumerate((.125, .160, .205, .275))]
def ob_site():                                                              # websites: a page with its check mark
    def b():
        slab(.285, .205, .020, .018, (0, 0, .118), LINEN(), .003); rbox((.285, .0215, .032), (0, 0, .2035), FOREST(), .006, 4); [ball(.0062, (-.122 + i * .020, -.0125, .2035), (CLAY, BRASS, CREAM)[i]()) for i in range(3)]; rbox((.12, .003, .012), (.03, -.0115, .2035), CREAM(), .004, 3)
        rbox((.110, .004, .078), (-.072, -.012, .132), SAGEP(), .004, 3); [line(.002, -.0115, .162 - i * .020, (.115, .095, .108)[i], INK() if i == 0 else GREY(), .0095 if i == 0 else .0065) for i in range(3)]; [line(-.127, -.0115, .072 - i * .018, (.255, .19)[i], GREY(), .0065) for i in range(2)]
    grp(b, (0, .01, 0), (-.10, 0, 0)); rbox((.17, .07, .016), (0, .03, .008), OAK(), .004); grp(lambda: tick(0, 0, 0, .046, BRASS(), INK()), (.112, -.045, .062))
def ob_slot():                                                              # placements: a page whose slot steps forward
    def b():
        slab(.200, .268, .014, .014, (0, 0, .140), PAPER(), .002); line(-.080, -.0085, .247, .105, INK(), .012); [line(-.080, -.0085, .222 - i * .015, (.16, .145)[i], GREY(), .0055) for i in range(2)]; [line(-.080, -.0085, .058 - i * .015, (.16, .12, .15)[i], GREY(), .0055) for i in range(3)]
        rbox((.164, .003, .112), (0, -.0085, .133), GREY(), .003, 2)
    grp(b, (0, .015, 0), (-.10, 0, 0)); rbox((.15, .06, .014), (0, .035, .007), OAK(), .004); p = poster('a_display', .150, (.028, -.052, .128), (-.10, 0, .10), .010, BRASS())
def ob_stats():                                                             # statistics: a tablet with a rising line
    def b():
        slab(.262, .190, .016, .018, (0, 0, 0), INK(), .004); slab(.240, .168, .003, .010, (0, -.0085, 0), PAPER(), 0)
        [rbox((.022, .004, h), (-.090 + i * .036, -.012, -.070 + h / 2), (FOREST if i == 4 else SAGEP)(), .003, 3) for i, h in enumerate((.030, .046, .040, .064, .092, .074))]; tube([(-.090, -.014, -.022), (-.054, -.014, .004), (-.018, -.014, -.004), (.018, -.014, .026), (.054, -.014, .060), (.092, -.014, .052)], .0035, CLAY())
    grp(b, (0, 0, .150), (-.20, 0, 0)); rbox((.11, .09, .014), (0, .02, .008), OAK(), .004); rbox((.034, .012, .07), (0, .026, .045), STEEL(), .004)
def ob_earn():                                                              # earnings: coins that have added up
    [stack(x, y, 0, n, .044) for x, y, n in ((-.092, .010, 9), (0, .024, 17), (.092, .012, 25))]; stack(-.040, -.062, 0, 4, .044); [cyl(.044, .0084, (.055, -.070, .012), BRASS(), (.16, .10, 0), .0015, 64)]
def ob_stamp():                                                             # campaign review: a stamp and what it just approved
    rbox((.235, .165, .004), (.010, -.010, .003), PAPER(), .001, 1, (0, 0, .10)); [rbox((.10 - i * .02, .006, .001), (-.035, .045 - i * .017, .0055), GREY(), 0, 1, (0, 0, .10)) for i in range(3)]; ring(.034, .0032, (.068, -.048, .0055), FOREST(), (0, 0, 0)); rbox((.026, .006, .002), (.062, -.052, .0062), FOREST(), .0005, 1, (0, 0, -.8)); rbox((.046, .006, .002), (.078, -.043, .0062), FOREST(), .0005, 1, (0, 0, .85))
    def s(): rbox((.105, .062, .014), (0, 0, .007), INK(), .003, 3); rbox((.110, .066, .034), (0, 0, .031), OAK(), .008, 5); cyl(.017, .070, (0, 0, .083), OAK(), (0, 0, 0), .004, 64, .013); ball(.034, (0, 0, .135), FOREST(), 1.06); ring(.0165, .004, (0, 0, .053), BRASS(), (0, 0, 0))
    grp(s, (-.045, .020, .006), (0, 0, .28), 1.22)
def ob_board():                                                             # live delivery: a small billboard, lit
    rbox((.270, .090, .016), (0, .0, .008), OAK(), .005, 4); [cyl(.0085, .13, (x, .012, .075), STEEL()) for x in (-.080, .080)]; rbox((.292, .020, .160), (0, .010, .208), INK(), .005, 4); p = 'a_video'; poster(p, .272, (0, -.004, .208), (0, 0, 0), .004, None, True)
    for x in (-.085, 0, .085): tube([(x, .010, .288), (x, -.012, .306), (x, -.042, .304)], .0035, BRASS()); rbox((.034, .018, .010), (x, -.048, .299), BRASS(), .004, 4, (.5, 0, 0))
def ob_wallet():                                                            # wallet: money loaded, a card half out
    def w():
        rbox((.245, .016, .155), (0, .012, .080), LEATH(), .008, 6); rbox((.200, .003, .110), (-.004, .003, .142), SAGEP(), .001, 2, (0, .03, 0)); rbox((.200, .003, .110), (.006, -.002, .130), LINEN(), .001, 2, (0, -.02, 0)); rbox((.140, .004, .088), (.030, -.007, .136), FOREST(), .008, 5, (0, -.10, 0)); rbox((.024, .0052, .018), (-.012, -.007, .160), BRASS(), .003, 3, (0, -.10, 0)); rbox((.250, .018, .130), (0, -.018, .067), LEATH(), .009, 6)
        cyl(.013, .008, (.085, -.029, .072), BRASS(), (math.pi / 2, 0, 0), .002); [rbox((.007, .0015, .0016), (-.114 + i * .0135, -.0275, .124), LINEN(), .0004, 1) for i in range(18)]
    grp(w, (0, 0, 0), (-.13, 0, .05))
def ob_conv():                                                              # conversions: a click that landed
    cyl(.120, .016, (0, 0, .008), LINEN(), (0, 0, 0), .004, 128); ring(.120, .004, (0, 0, .015), BRASS(), (0, 0, 0)); cyl(.074, .024, (0, 0, .012), FOREST(), (0, 0, 0), .004, 128); k = .205
    P = [(0, 0), (0, 1.0), (.235, .785), (.385, 1.12), (.545, 1.045), (.395, .72), (.705, .71)]; prof = [((x - .24) * k, (1.12 - y) * k) for x, y in P]
    grp(lambda: (prism([(x, z) for x, z in prof], .034, (0, 0, 0), CREAM(), .006), prism(prof, .010, (0, .021, 0), INK(), .003)), (.0, -.005, .030), (-.10, 0, .16)); grp(lambda: tick(0, 0, 0, .036, CLAY()), (.108, -.050, .052))
OBS = {'campaign-posting': ob_post, 'targeting': ob_target, 'preflight': ob_check, 'campaign-reports': ob_report, 'websites': ob_site, 'placements': ob_slot, 'statistics': ob_stats, 'earnings': ob_earn, 'campaign-review': ob_stamp, 'live-delivery': ob_board, 'wallet': ob_wallet, 'conversions': ob_conv}


def icon():                                                                 # one object by itself on nothing, with its own shadow: menus and cards
    S.render.film_transparent = True; bpy.ops.mesh.primitive_plane_add(size=6); bpy.context.object.is_shadow_catcher = True; grp(OBS[STATE], (0, 0, 0), (0, 0, math.radians(-24)))
    cam = bpy.data.cameras.new('c'); cam.sensor_width = 36; o = bpy.data.objects.new('c', cam); S.collection.objects.link(o); at = Vector((.02, 0, .150)); o.location = at + Vector((0, -2.4, 1.12)); d = (at - o.location).length; cam.lens = 36 * d / .76; o.rotation_euler = (at - o.location).to_track_quat('-Z', 'Y').to_euler(); S.camera = o
    def area(loc, size, e, col): l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.color = col; l.size = size; q = bpy.data.objects.new('a', l); S.collection.objects.link(q); q.location = loc; q.rotation_euler = (at - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    area((-1.2, -1.3, 2.6), 1.5, 66, (1, .94, .86)); area((1.8, -1.6, 1.3), 1.6, 20, (.94, .97, 1)); area((.3, 1.6, 1.9), 1.2, 22, (1, .97, .92)); w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.96, .97, 1, 1); bg.inputs[1].default_value = .8


# ---------------------------------------------------------------- the sets, dressed for ads
def clock_ads():                                                            # campaign review: the clock, a stamp on its paper, a tray of campaigns
    room((.55, .63, .50), .44); X, Zc, R = .62, 1.09, .455; cyl(R + .02, .07, (X, -.045, Zc), FOREST(), (math.pi / 2, 0, 0), .02, 160); cyl(R, .012, (X, -.085, Zc), WHITE(), (math.pi / 2, 0, 0), .001, 200); ring(R + .008, .020, (X, -.09, Zc), BRASS()); rec('dial', X, -.095, Zc, 2 * R, 2 * R); Z = .44
    grp(ob_stamp, (.04, -.34, Z), (0, 0, .10), 1.05); box((.36, .28, .012), (1.26, -.34, Z + .008), OAKD(), 0); [box(s, l, OAK(), .004) for s, l in (((.38, .014, .05), (1.26, -.48, Z + .026)), ((.38, .014, .05), (1.26, -.20, Z + .026)), ((.014, .28, .05), (1.077, -.34, Z + .026)), ((.014, .28, .05), (1.443, -.34, Z + .026)))]; cards(1.26, -.34, Z + .014, .29, .21, 9, [LINEN(), PAPER(), SAGEP()], .03); prop('potted_plant_02', (1.56, -.18, Z), .30, .5)


def bare_ads():                                                             # counters behind the three devices
    room({'quick-commerce': (.55, .63, .50), 'self-checkout': (.54, .66, .59), 'models': (.70, .66, .52)}[STATE], .46); Z = .46
    if STATE == 'quick-commerce': grp(ob_stamp, (-1.42, -.34, Z), (0, 0, .1), .9); cards(1.44, -.34, Z, .22, .17, 9, [LINEN(), CLAY(), SAGEP()], .1)
    if STATE == 'self-checkout': grp(ob_check, (-1.44, -.30, Z), (0, 0, .12), 1.0); prop('potted_plant_02', (1.46, -.22, Z), .32, .5)
    if STATE == 'models': grp(ob_slot, (-1.44, -.30, Z), (0, 0, .12), 1.0); [stack(1.36 + q * .10, -.32, Z, n, .042) for q, n in enumerate((7, 13))]


def cards(x, y, z, w, d, n, cols, turn=0., t=.0105):                          # a pile of printed cards
    for i in range(n): rbox((w * random.uniform(.985, 1), d, t * .94), (x + random.uniform(-.004, .004), y + random.uniform(-.004, .004), z + t * (i + .5)), cols[(i // 3) % len(cols)], .0016, 2, (0, 0, turn + random.uniform(-.02, .02)))
    return z + n * t


def wall_ads():
    room((.66, .67, .56), .30, 'floor'); X, cw, ch, t, d = .655, .385, .375, .022, .30; w, h = 4 * cw + 5 * t, 3 * ch + 4 * t; z0 = .30 + .055; y = -d / 2 - .01
    box((w, .012, h), (X, -.012, z0 + h / 2), OAKD(), 0); [box((t, d, h), (X - w / 2 + t / 2 + i * (cw + t), y, z0 + h / 2), OAKV(), .002) for i in range(5)]; [box((w, d + .004, t), (X, y, z0 + t / 2 + i * (ch + t)), OAK(), .002) for i in range(4)]; box((w - .04, d - .06, .055), (X, y + .02, .3275), OAKD(), .002)
    for i, fn in enumerate(OBS.values()):
        r, c = i // 4, i % 4; x, z = X - w / 2 + t + cw / 2 + c * (cw + t), z0 + t + (2 - r) * (ch + t); rec(f'c{i}', x, -d - .01, z + ch / 2, cw, ch); label(x, -d - .022, z + .004, .30, .052, f'l{i}'); grp(fn, (x, -.17, z + .010), (0, 0, -.10), .98 if i not in (9,) else .92)
    prop('potted_plant_04', (-.32, -.30, .30), .50, .4)


def rail_ads():
    room((.62, .56, .63), .30, 'floor'); z = 1.50; tube([(.02, -.20, z), (.7, -.20, z), (1.46, -.20, z)], .012, BRASS()); [(box((.022, .20, .022), (x, -.10, z), BRASS(), .006, 4), cyl(.034, .012, (x, -.006, z), BRASS(), (math.pi / 2, 0, 0))) for x in (.10, 1.38)]; [cyl(.02, .02, (x, -.20, z), BRASS(), (0, math.pi / 2, 0), .006) for x in (.012, 1.468)]
    for i in range(4): rec(f'h{i}', .21 + i * .355, -.20, z, .33, .33)
    box((1.05, .36, .09), (.74, -.42, .30 + .335), KNIT('bench', (.36, .43, .35)), .035, 8); [box((.035, .035, .29), (.74 + sx * .46, -.42 + sy * .13, .30 + .145), OAKV(), .004) for sx in (-1, 1) for sy in (-1, 1)]; box((1.0, .30, .03), (.74, -.42, .30 + .28), OAK(), .004)
    cards(1.06, -.42, .30 + .38, .22, .20, 9, [LINEN(), CLAY(), SAGEP()], .12); [cyl(.020 + q * .002, .42, (.40 + q * .010, -.40 - q * .035, .30 + .402 + q * .012), (PAPER(), LINEN(), PAPER())[q], (0, math.pi / 2, .06 + q * .07), .002) for q in range(3)]; prop('potted_plant_04', (-.22, -.30, .30), .52, .4)


def tray_ads():
    room((.76, .575, .51), .46); Z = .46; screen(.80, Z + .655, .575, 1.17, -.26, .016, .024, 'phone', corner=.058); box((.34, .20, .02), (.80, -.24, Z + .010), INK(), .006, 4); box((.30, .05, .05), (.80, -.25, Z + .04), INK(), .01, 4)
    box((.52, .30, .012), (.14, -.36, Z + .008), OAKD(), 0); [box(s, l, OAK(), .004) for s, l in (((.54, .014, .055), (.14, -.51, Z + .028)), ((.54, .014, .055), (.14, -.21, Z + .028)), ((.014, .30, .055), (-.123, -.36, Z + .028)), ((.014, .30, .055), (.403, -.36, Z + .028)), ((.010, .29, .045), (.052, -.36, Z + .025)), ((.010, .29, .045), (.228, -.36, Z + .025)))]
    for x, m in ((-.035, (FOREST(), LINEN())), (.14, (CLAY(), LINEN())), (.315, (SAGEP(), LINEN()))): cards(x, -.36, Z + .014, .145, .24, 8, m)
    prop('potted_plant_02', (1.32, -.24, Z), .46, .5); prop('ceramic_vase_01', (1.52, -.40, Z), .22)


def desk_ads():                                                             # conversions: a screen, a reader and the note it answers
    room((.74, .50, .39), .46, 'marble'); Z = .46; screen(.62, Z + .60, 1.02, .60, -.24, .018, .026, 'screen'); box((.06, .05, .28), (.62, -.20, Z + .14), STEEL(), .012, 6); box((.36, .24, .014), (.62, -.24, Z + .007), STEEL(), .006, 4)
    grp(ob_conv, (.06, -.36, Z), (0, 0, .12), .92); screen(1.17, Z + .165, .105, .125, -.44, .012, .03, 'reader'); box((.129, .034, .15), (1.17, -.44, Z + .075), INK(), .014, 6); [box((.026, .006, .013), (1.17 + (i % 3 - 1) * .034, -.459, Z + .072 - (i // 3) * .021), plain('keys', (.10, .11, .10), .5), .003) for i in range(9)]
    cards(1.43, -.32, Z, .20, .16, 7, [LINEN(), SAGEP()], .1); prop('potted_plant_04', (-.22, -.18, Z), .26, .4)


def oms_ads():
    room((.50, .575, .61), .46); X, Z, w, h, d = .70, .46, .46, .92, .36
    for i in range(3):
        x = X + (i - 1) * (w + .035); box((w, .012, h), (x, -.02, Z + h / 2 + .03), OAKD(), 0); [box((.022, d, h), (x + s * (w / 2 - .011), -d / 2 - .02, Z + h / 2 + .03), OAKV(), .002) for s in (-1, 1)]; [box((w, d, .022), (x, -d / 2 - .02, Z + .03 + q), OAK(), .002) for q in (.011, h - .011, h * .5)]
        box((w - .05, .016, h * .42), (x, -d - .012, Z + .03 + h * .25), FOREST(), .004); box((w * .5, .014, .035), (x, -d - .024, Z + .03 + h * .385), BRASS(), .006, 4); box((w * .42, .016, .010), (x, -d - .028, Z + .03 + h * .385), INK(), .002)
        label(x, -d - .024, Z + .03 + h * .20, .25, .105, f'l{i}'); rec(f's{i}', x, -d - .03, Z + .03 + h * .75, w - .05, h * .45); rec(f'b{i}', x, -d - .03, Z + .03 + h / 2, w, h)
    q = Z + .03 + h * .5 + .012
    for i, (f, wd) in enumerate((('a_native', .235), ('a_display', .255), ('a_video', .300))): x = X + (i - 1) * (w + .035); p = poster(f, wd, (x, -.20, 0), (-.10, 0, .05 * (1 - i)), .008, OAKD()); p.location.z = q + p['h'] / 2 + .012; box((wd * .8, .05, .012), (x, -.21, q + .005), OAKD(), .002)
    cyl(.050, .010, (-.13, -.40, Z + .005), OAKD()); ball(.044, (-.13, -.40, Z + .012), BRASS()); cyl(.007, .018, (-.13, -.40, Z + .062), BRASS())
    prop('ceramic_vase_02', (X - w - .06, -.18, Z + .03 + h), .20); grp(ob_board, (X, -.18, Z + .03 + h), (0, 0, -.08), .62); prop('potted_plant_02', (X + w + .06, -.2, Z + .03 + h), .30, .8)


def rack_ads():                                                             # websites: one shelf per section of the site, one tray per page
    room((.62, .585, .50), .30, 'concrete'); X, cw, ch, t, d = .67, .206, .30, .02, .42; w = 7 * cw; z0 = .30
    for x in (X - w / 2 - .02, X + w / 2 + .02):
        for y in (-.03, -d): box((.032, .032, 1.32), (x, y, z0 + .66), FOREST(), .003); [box((.034, .002, .008), (x, y - .017, z0 + .06 + q * .05), INK(), 0) for q in range(25)] if y < -.1 else None
    kf, sg, cr = KRAFT(), plain('bin1', (.30, .37, .30), .6, bump=.15), plain('bin2', (.62, .55, .42), .6, bump=.15); cols = [FOREST, LINEN, CLAY, SAGEP, NIGHT]
    for r in range(3):
        z = z0 + .14 + (2 - r) * (ch + .085); box((w + .06, d, t), (X, -d / 2 - .015, z), OAK(), .002); box((w + .07, .014, .062), (X, -d - .02, z - .012), FOREST(), .003)
        for c in range(7):
            x = X - w / 2 + cw / 2 + c * cw; m = (sg, cr, kf)[(c * 2 + r) % 3]; bw, bh, bd = cw - .026, .165, .34; zz = z + t / 2; yy = -d / 2 - .02
            box((bw, .008, bh * .62), (x, yy - bd / 2, zz + bh * .31), m, .003); [box((.008, bd, bh), (x + s * (bw / 2 - .004), yy, zz + bh / 2), m, .003) for s in (-1, 1)]; box((bw, .008, bh), (x, yy + bd / 2, zz + bh / 2), m, .003); box((bw, bd, .008), (x, yy, zz + .006), m, 0)
            for q in range(7):                                                # pages standing in the tray, one of them with a coloured tab
                hh = .176 + ((q * 5 + c + r) % 4) * .010; rbox((bw - .030, .0045, hh), (x + ((q + c) % 3 - 1) * .003, yy + .130 - q * .040, zz + .010 + hh / 2), PAPER() if q % 3 else cols[(c * 3 + r + q) % 5](), .002, 2, (-.07, 0, 0))
            rbox((.044, .005, .020), (x - .045 + ((c * 2 + r) % 4) * .030, yy - .112, zz + .206), cols[(c + r * 2) % 5](), .002, 2, (-.07, 0, 0)); label(x, -d - .031, z - .012, .115, .036, f'l{r * 7 + c}'); rec(f'c{r * 7 + c}', x, yy - bd / 2 - .01, zz + .13, cw - .01, .27)
    y = -1.25; x = -.10; box((.115, .034, .235), (x, y, .775), INK(), .02, 8); box((.093, .002, .155), (x, y - .0185, .80), WHITE(), .006); rec('hand', x, y - .02, .80, .093, .155); box((.05, .03, .17), (x, y + .012, .592), INK(), .014, 6); box((.075, .012, .02), (x, y - .017, .70), plain('key', (.75, .5, .12), .4), .006); cyl(.12, .014, (x, y, .5), OAK()); cyl(.022, .20, (x, y, .40), OAKV()); cyl(.10, .014, (x, y, .307), OAKD())


def shelf_ads():                                                            # statistics: twelve compartments, a pile of printed cards in each
    room((.47, .52, .37), .30, 'floor'); X, cw, ch, t, d = .72, .355, .355, .022, .33; w, h = 4 * cw + 5 * t, 3 * ch + 4 * t; z0 = .30 + .07; y = -d / 2 - .01
    box((w, .012, h), (X, -.012, z0 + h / 2), OAKD(), 0)
    for i in range(5): box((t, d, h), (X - w / 2 + t / 2 + i * (cw + t), y, z0 + h / 2), OAKV(), .002)
    for i in range(4): box((w, d + .004, t), (X, y, z0 + t / 2 + i * (ch + t)), OAK(), .002)
    box((w - .04, d - .06, .07), (X, y + .02, .335), OAKD(), .002); M = [(LINEN(), PAPER()), (CLAY(), PAPER()), (FOREST(), PAPER()), (NIGHT(), PAPER())]; MOVE[0] = set()
    for r in range(3):
        for c in range(4):
            x, z = X - w / 2 + t + cw / 2 + c * (cw + t), z0 + t + (2 - r) * (ch + t); rec(f'c{r * 4 + c}', x, -d - .01, z + ch / 2, cw, ch); label(x, -d - .016, z - t / 2, .13, .034, f'l{r * 4 + c}')
            if STATE != 'empty': old = set(bpy.data.objects); cards(x, y - .02, z, .235, .24, 20, M[c], 0, .0118); MOVE[0] |= set(bpy.data.objects) - old
    prop('potted_plant_04', (-.30, -.30, .30), .50, .4)


def scan_ads():                                                             # pre-flight: six ads in a basket, a scanner, a bag
    room((.54, .66, .59), .46); Z = .46; prop('wicker_basket_01', (.08, -.34, Z), .42, 0.); rec('basket', .08, -.45, Z + .20, .36, .2); F = ['a_serum', 'a_story', 'a_ledger', 'a_native', 'a_display', 'a_grocer']; HH = [.300, .310, .290, .232, .222, .236]; WW = [.20, .185, .19, .19, .20, .155]
    for i in range(6):
        back = i < 3; x = -.030 + (i % 3) * .112 + (.006 if back else -.004); y = -.275 if back else -.375; lo = .185 if back else .118; rec(f'i{i}', x, y, Z + (lo + HH[i] + .02) / 2, .15, HH[i] + .02 - lo)
        if STATE == 'empty': continue
        old = set(bpy.data.objects); p = poster(F[i], WW[i] * .86, (x, y, 0), (-.13, (.05, -.03, .06, -.05, .02, .07)[i], 0), .006); p.location.z = Z + HH[i] - p['h'] / 2; MOVE[i] = set(bpy.data.objects) - old
    box((.06, .05, .36), (.70, -.17, Z + .18), STEEL(), .012, 6); box((.30, .22, .014), (.70, -.20, Z + .007), STEEL(), .006, 4); screen(.70, Z + .68, .92, .62, -.22, name='screen'); box((.20, .15, .05), (.70, -.46, Z + .025), INK(), .012, 6); box((.15, .10, .004), (.70, -.465, Z + .052), plain('glass', (.10, .02, .02), .08, coat=1.), .004); rec('scan', .70, -.465, Z + .06, .16, .1)
    paperbag((1.32, -.30, Z), .32, .18, .36, plain('bagg', (.022, .072, .050), .7, bump=.2)); rec('bag', 1.32, -.30, Z + .34, .32, .1); prop('potted_plant_02', (1.56, -.16, Z), .26, .5)


def formats():                                                              # ad formats: a page on a desk screen and on a phone
    room((.70, .63, .50), .46); Z = .46; screen(.42, Z + .64, 1.14, .72, -.22, .018, .026, 'screen'); box((.07, .05, .28), (.42, -.18, Z + .14), STEEL(), .012, 6); box((.40, .26, .014), (.42, -.22, Z + .007), STEEL(), .006, 4)
    screen(1.225, Z + .345, .305, .62, -.44, .012, .020, 'phone', corner=.036); box((.18, .13, .014), (1.225, -.42, Z + .008), INK(), .004, 4); cards(-.20, -.40, Z, .18, .17, 9, [CLAY(), LINEN(), SAGEP()], .14); prop('ceramic_vase_01', (-.32, -.22, Z), .22)


def lay_ads():                                                              # tables from above, with proofs on them
    if STATE == 'campaign-reports': flat('oak', (.94, .94, .94)); lie_(('a_display', -1.36, .44, .40, .10), ('a_native', 1.34, .46, .36, -.12)); phone(-1.30, -.34, .10); pen(1.12, -.66, .5); [stack(1.36 + (q % 2) * .11, -.30 - (q // 2) * .13, 0, 3 + q * 2, .044) for q in range(4)]; [sheetp(-1.02 + q * .02, -.74, .15, .10, .1 * q, (CLAY, SAGEP, FOREST)[q](), .003 + q * .003) for q in range(3)]
    if STATE == 'ad-formats': flat('linen', (.80, .74, .62)); lie_(('a_story', -1.38, .30, .30, .08), ('a_social', -1.28, -.52, .40, -.06), ('a_pop', 1.36, .44, .40, -.08), ('a_push', 1.32, -.10, .42, .07), ('a_grocer', 1.40, -.62, .26, .05)); pen(1.00, .74, .3, CLAY())
    if STATE == 'advertisers': flat('plaster', (.78, .68, .62)); lie_(('a_serum', -1.36, .36, .34, .08), ('a_ledger', 1.38, .30, .34, -.08)); phone(1.32, -.50, -.12); [sheetp(-1.38 + q * .10, -.52 + (q % 2) * .03, .085, .085, .15 * q, (CLAY, LINEN, SAGEP, FOREST)[q](), .003 + q * .002) for q in range(4)]; pen(-1.08, -.76, .4)
    if STATE == 'contact': flat('linen', (.82, .80, .70)); lie_(('a_cafe', -1.34, .44, .40, .07),); phone(1.34, .34, .10); pen(1.10, -.62, .8); prop('potted_plant_01', (-1.60, -.72, 0), .55, .4); rbox((.24, .16, .004), (1.38, -.34, .004), KRAFT(), .001, 1, (0, 0, -.12))
def lie_(*L): [poster(f, w, (x, y, .006), (-math.pi / 2, 0, 0) if 0 else (-math.pi / 2, 0, r), .006) for f, x, y, w, r in L]


ADS = {'icon': icon, 'quick-commerce': clock_ads, 'bareads': bare_ads, 'wall': wall_ads, 'clienteling': rail_ads, 'storefront': tray_ads, 'pos': desk_ads, 'oms': oms_ads, 'wms': rack_ads, 'endless-aisle': shelf_ads, 'self-checkout': scan_ads, 'formats': formats, 'layads': lay_ads}


# ================================================================ our own opening, our own films, and the desks behind the console screens
U = lambda u: (u - .5) * 3.2                                                 # a place in the picture (0..1) as metres on the wall
Vz = lambda v: 1.9 - v * 1.8
def rect(q, y): return U(q[0] + q[2] / 2), Vz(q[1] + q[3] / 2), q[2] * 3.2, q[3] * 1.8


def hero_board():                                                            # the homepage: a lit billboard over a working counter. Its face is left white for the page to turn
    room((.80, .72, .60), .44); Z = .44; X, zc, w, h = .655, 1.185, 1.60, .90
    rbox((w + .09, .10, h + .09), (X, -.075, zc), INK(), .014, 5); rbox((w + .030, .016, h + .030), (X, -.128, zc), BRASS(), .005, 3); rbox((w, .012, h), (X, -.134, zc), WHITE(), 0, 1); rec('board', X, -.142, zc, w, h)
    for x in (-.60, -.20, .20, .60): tube([(X + x, -.05, zc + h / 2 + .03), (X + x, -.10, zc + h / 2 + .085), (X + x, -.27, zc + h / 2 + .080)], .008, BRASS()); rbox((.12, .055, .030), (X + x, -.30, zc + h / 2 + .066), INK(), .010, 5, (.45, 0, 0))
    grp(ob_post, (-.02, -.40, Z), (0, 0, .10), 1.25); grp(ob_check, (.36, -.40, Z), (0, 0, -.12), .92); grp(ob_stamp, (.80, -.42, Z), (0, 0, .05), .98); grp(ob_earn, (1.20, -.40, Z), (0, 0, 0), .95); prop('potted_plant_02', (1.50, -.24, Z), .30, .5); cards(-.40, -.42, Z, .20, .16, 7, [LINEN(), CLAY(), SAGEP()], .12)


def desk_ads2(q, tint, props, phone_=None):                                  # one large screen at an exact place, a phone beside it, and what belongs to that desk on the left
    room(tint, .46); Z = .46; x, z, w, h = rect(q, 0); screen(x, z, w, h, -.24, .016, .026, 'screen', corner=.010); b = z - h / 2 - .016; box((.09, .05, b - Z), (x, -.20, Z + (b - Z) / 2), STEEL(), .010, 5); box((.52, .28, .014), (x, -.25, Z + .007), STEEL(), .006, 4)
    if phone_: x, z, w, h = rect(phone_, 0); screen(x, z, w, h, -.46, .010, .020, 'phone', corner=.040); box((.17, .13, .012), (x, -.44, Z + .007), INK(), .004, 4)
    props(Z)
def P_adv(Z): grp(ob_post, (-1.02, -.36, Z), (0, 0, .12), 1.25); cards(-1.40, -.36, Z, .22, .18, 10, [LINEN(), CLAY(), SAGEP()], .12); prop('potted_plant_04', (-.72, -.18, Z), .28, .4)
def P_pub(Z): grp(ob_slot, (-1.12, -.34, Z), (0, 0, .14), 1.25); grp(ob_earn, (-.76, -.38, Z), (0, 0, 0), .85); prop('ceramic_vase_01', (-1.44, -.24, Z), .26)
def P_adm(Z): grp(ob_stamp, (-1.06, -.38, Z), (0, 0, .12), 1.30); cards(-1.42, -.34, Z, .24, .19, 14, [PAPER(), SAGEP(), PAPER()], .10); prop('potted_plant_02', (-.70, -.20, Z), .28, .5)
def P_tst(Z): grp(ob_check, (-1.14, -.32, Z), (0, 0, .12), 1.25); grp(ob_conv, (-.78, -.40, Z), (0, 0, .1), .82); cards(-1.46, -.40, Z, .14, .14, 6, [CLAY(), LINEN(), FOREST()], .2)
def P_all(Z): grp(ob_board, (-1.18, -.34, Z), (0, 0, .10), 1.10); grp(ob_earn, (-.80, -.40, Z), (0, 0, 0), .78); prop('potted_plant_04', (-1.50, -.20, Z), .30, .4)
LQ, PQ, SQ = (.3601, .1581, .5126, .5714), (.846, .4478, .115, .4438), (.4126, .1528, .5193, .5774)
def desks(): {'adv': lambda: desk_ads2(LQ, (.62, .66, .55), P_adv, PQ), 'pub': lambda: desk_ads2(LQ, (.80, .71, .55), P_pub, PQ), 'adm': lambda: desk_ads2(LQ, (.75, .62, .56), P_adm, PQ), 'tst': lambda: desk_ads2(LQ, (.58, .65, .69), P_tst, PQ), 'all': lambda: desk_ads2(SQ, (.76, .62, .56), P_all)}[STATE]()


def launch():                                                                # the counter where a day is funded: screen, reader, printer, and the shelf of tools above
    room((.60, .68, .58), .46, 'marble'); Z = .46; q = (.1391, .293, .381, .4339); x, z, w, h = rect(q, 0); screen(x, z, w, h, -.24, .018, .028, 'till', corner=.008); b = z - h / 2 - .018; box((.09, .05, b - Z), (x, -.20, Z + (b - Z) / 2), STEEL(), .010, 5); box((.46, .26, .014), (x, -.25, Z + .007), STEEL(), .006, 4)
    x, z, w, h = rect((.5625, .6508, .0521, .0754), 0); screen(x, z, w, h, -.44, .010, .026, 'reader', corner=.010); box((w + .026, .030, .17), (x, -.44, Z + .085), INK(), .014, 6); [box((.030, .006, .014), (x + (i % 3 - 1) * .042, -.457, Z + .125 - (i // 3) * .025), plain(f'k{i // 9}', (.10, .11, .10), .5), .003) for i in range(12)]
    a, b = U(.672), U(.866); px_, pw = (a + b) / 2, b - a; top = Vz(.65); ph = top - Z
    box((pw, .34, ph), (px_, -.33, Z + ph / 2), CREAM(), .035, 10); box((pw * .96, .20, .012), (px_, -.36, top - .002), INK(), .004, 3); box((pw * .90, .014, .018), (px_, -.36, top + .006), STEEL(), .002); box((.16, .004, .040), (px_ + pw * .30, -.502, Z + .06), INK(), .003); cyl(.016, .010, (px_ - pw * .40, -.504, Z + .06), FOREST(), (math.pi / 2, 0, 0))
    s = 1.44; box((.92, .22, .030), (1.02, -.115, s), OAK(), .004); [tube([(q_, -.01, s - .15), (q_, -.02, s - .05), (q_, -.19, s - .018)], .008, BRASS()) for q_ in (.70, 1.34)]
    [grp(f, (.70 + i * .30, -.115, s + .015), (0, 0, -.06), k) for i, (f, k) in enumerate(((ob_board, .72), (ob_target, .70), (ob_slot, .72)))]; prop('potted_plant_04', (-1.42, -.22, Z), .40, .4); prop('ceramic_vase_01', (1.44, -.26, Z), .24)


# ---------------------------------------------------------------- films: one finished action each, then it rests. The last frame is the still
FR = bpy.context.scene.render
def keys(o, *K):
    """K: (frame, dx, dy, dz, scale) from where the thing stands"""
    l, s = o.location.copy(), o.scale.copy()
    for f, dx, dy, dz, k in K: o.location = l + Vector((dx, dy, dz)); o.scale = s * max(k, .001); o.keyframe_insert('location', frame=f); o.keyframe_insert('scale', frame=f)
def _curves(a):
    if hasattr(a, 'fcurves') and len(getattr(a, 'fcurves', [])): return list(a.fcurves)
    return [c for L in a.layers for st in L.strips for bag in st.channelbags for c in bag.fcurves]
def settle():
    for o in bpy.data.objects:
        if o.animation_data and o.animation_data.action:
            for c in _curves(o.animation_data.action):
                for p in c.keyframe_points: p.interpolation = 'BEZIER'; p.handle_left_type = p.handle_right_type = 'AUTO_CLAMPED'
def drop(o, f, h=.34, n=11): keys(o, (1, 0, 0, h + 2.2, 1), (f, 0, 0, h + 2.2, 1), (f + 1, 0, -.02, h, 1), (f + n, 0, 0, 0, 1), (f + n + 3, 0, 0, .012, 1), (f + n + 6, 0, 0, 0, 1))


def f_plan():                                                                # a campaign is pinned up: three ads, a tick for each
    room((.80, .69, .62), .46); Z = .46; X, zc, w, h = .52, 1.14, 1.90, .86; box((w + .06, .03, h + .06), (X, -.016, zc), OAK(), .006, 4); box((w, .012, h), (X, -.034, zc), pbr('felt', 'rough_linen', 2.2, (.52, .56, .47), mono=1., nor=.9, rough=.95), 0)
    for i, (f, wd, x, z, r) in enumerate((('a_native', .50, -.60, .02, -.02), ('a_story', .37, .04, .0, .015), ('a_display', .54, .62, .02, -.012))):
        p = poster(f, wd, (X + x, -.052, zc + z), (0, r, 0), .006); a = 6 + i * 15; keys(p, (1, 0, -3.5, .3, 1), (a, 0, -3.5, .3, 1), (a + 1, .02, -.40, .10, 1), (a + 11, 0, 0, 0, 1)); hh = p['h']
        g = grp(lambda: tick(0, 0, 0, .052, FOREST()), (X + x + wd / 2 - .02, -.068, zc + z - hh / 2 + .03)); keys(g, (1, 0, 0, 0, 0), (52 + i * 7, 0, 0, 0, 0), (57 + i * 7, 0, 0, 0, 1.18), (61 + i * 7, 0, 0, 0, 1))
        [cyl(.012, .012, (X + x, -.064, zc + z + hh / 2 - .025), BRASS(), (math.pi / 2, 0, 0), .003, 32)] if 0 else None
    grp(ob_post, (-.10, -.40, Z), (0, 0, .10), 1.05); grp(ob_check, (1.24, -.38, Z), (0, 0, -.12), .85); cards(.66, -.40, Z, .20, .16, 8, [LINEN(), CLAY(), SAGEP()], .1)


def f_visit():                                                               # somebody comes: the pin lands on its rings, the cursor beside it, the coins add up
    room((.62, .67, .54), .46); Z = .46
    g = grp(lambda: [cyl(r, h, (0, 0, h / 2), m, (0, 0, 0), .003, 128) for r, h, m in ((.150, .014, LINEN()), (.106, .024, SAGEP()), (.060, .034, LINEN()), (.026, .042, CLAY()))], (-.02, -.38, Z), (0, 0, 0), 2.35); pn = grp(lambda: (cyl(.004, .115, (0, 0, .10), CLAY(), (0, 0, 0), .0, 64, .046), ball(.0535, (0, 0, .192), CLAY(), 1.), ball(.021, (-.006, -.040, .200), CREAM(), 1.)), (-.02, -.38, Z), (0, 0, 0), 2.35); drop(pn, 6, .50)
    c = grp(ob_board, (.70, -.24, Z), (0, 0, 0), 2.60); b = grp(lambda: paperbag((0, 0, 0), .24, .14, .26, plain('bagg', (.022, .072, .050), .7, bump=.2)), (1.36, -.46, Z), (0, 0, 0), 1.25); drop(b, 26, .34)
    n = 0
    for x, y, m in ((.98, -.52, 7), (1.09, -.55, 13)):
        for i in range(m): o = cyl(.048, .0092, (x + random.uniform(-.0008, .0008), y, Z + .0048 + i * .0096), BRASS(), (0, 0, 0), .0014, 48); keys(o, (1, 0, 0, 2.4, 1), (44 + n * 2, 0, 0, 2.4, 1), (45 + n * 2, 0, 0, .22, 1), (50 + n * 2, 0, 0, 0, 1)); n += 1
    prop('potted_plant_04', (1.50, -.16, Z), .56, .4)


def f_same():                                                                # nothing moves but the new slot: it steps into the page that was already there
    room((.80, .70, .58), .46); Z = .46; k = 3.30
    def page():
        slab(.200, .268, .014, .014, (0, 0, .140), PAPER(), .002); line(-.080, -.0085, .247, .105, INK(), .012); [line(-.080, -.0085, .222 - i * .015, (.16, .145)[i], GREY(), .0055) for i in range(2)]; [line(-.080, -.0085, .058 - i * .015, (.16, .12, .15)[i], GREY(), .0055) for i in range(3)]; rbox((.164, .003, .112), (0, -.0085, .133), GREY(), .003, 2)
    grp(page, (.30, -.26, Z + .03), (-.06, 0, 0), k); rbox((.50, .16, .03), (.30, -.22, Z + .015), OAK(), .006); p = poster('a_display', .160 * k * .98, (.30, -.34, Z + .03 + .133 * k), (-.06, 0, 0), .014, BRASS()); keys(p, (1, .55, -.55, .10, 1), (12, .55, -.55, .10, 1), (34, .06, -.16, .02, 1), (46, 0, 0, 0, 1))
    grp(ob_wallet, (.98, -.40, Z), (0, 0, .05), 1.65); paperbag((1.42, -.24, Z), .28, .16, .40, KRAFT()); carton(.26, .22, .16, (-.34, -.30, Z), .1, True)


def f_road():                                                                # from an idea to a visit: five things arrive in their order
    room((.68, .73, .66), .46); Z = .46
    for i, (fn, k, r) in enumerate(((ob_post, 1.18, .10), (ob_check, 1.12, 0), (ob_stamp, 1.18, .05), (ob_board, 1.30, 0), (ob_conv, 1.18, .08))): g = grp(fn, (-.66 + i * .505, -.36, Z), (0, 0, r), k * 1.12); drop(g, 5 + i * 13, .26, 10)
    s = 1.30; box((1.50, .20, .028), (.40, -.105, s), OAK(), .004); [tube([(q, -.01, s - .15), (q, -.02, s - .05), (q, -.17, s - .018)], .008, BRASS()) for q in (-.16, .96)]; prop('potted_plant_02', (.94, -.11, s + .014), .26, .5); poster('a_native', .27, (-.10, -.10, s + .014 + .121), (-.10, 0, .04), .008, OAKD()); poster('a_video', .34, (.36, -.10, s + .014 + .100), (-.10, 0, -.03), .008, OAKD())
FILM = {'plan': (f_plan, 78), 'visit': (f_visit, 84), 'same': (f_same, 56), 'road': (f_road, 78)}


def film_():
    fn, n = FILM[STATE]; fn(); settle(); S.frame_start, S.frame_end = 1, n; S.frame_set(n); FR.use_persistent_data = True
    if os.environ.get('MOVE'):                                              # the whole film, one picture a frame; the still is rendered by the usual call
        global SPP, W
        import atexit
        d = f'{OUT}/film_{STATE}'; os.makedirs(d, exist_ok=True); FR.engine = 'CYCLES'; P_ = bpy.context.preferences.addons['cycles'].preferences; P_.compute_device_type = 'METAL'; P_.get_devices(); [setattr(x, 'use', x.type == 'METAL') for x in P_.devices]; S.cycles.device = 'GPU'; S.cycles.samples = SPP; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.denoising_use_gpu = True; S.render.threads_mode = 'FIXED'; S.render.threads = 3; S.cycles.max_bounces = 5; S.cycles.sample_clamp_indirect = 6; S.cycles.seed = 3; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Punchy'; S.view_settings.exposure = .34; FR.resolution_x = W; FR.resolution_y = round(W * 9 / 16); FR.image_settings.file_format = 'JPEG'; FR.image_settings.quality = 95; FR.filepath = d + '/'; S.render.fps = 24
        bpy.ops.render.render(animation=True); print('done film', STATE, n); os._exit(0)


ADS.update({'hero_board': hero_board, 'desks': desks, 'launch': launch, 'film': film_})
