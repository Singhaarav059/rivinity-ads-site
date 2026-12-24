# read by studio6.py: tables seen from straight above. The middle stays clear for papers; goods lie round the edge. x right, y up the page
def flat(surface, tint=(1, 1, 1)):
    M = {'oak': lambda: pbr('t_oak', 'oak_veneer_01', .9, tuple(a * b for a, b in zip((.98, .76, .50), tint)), nor=.5), 'linen': lambda: pbr('t_lin', 'rough_linen', 1.6, tint, mono=1., nor=1.1, rough=.95, gain=1.1), 'stone': lambda: pbr('t_sto', 'smooth_concrete_floor', .8, tint, mono=1., nor=.5, rough=.8), 'marble': lambda: pbr('t_mar', 'marble_01', .8, tint, mono=.5, nor=.1, rough=.25, gain=1.15), 'plaster': lambda: pbr('t_pla', 'painted_plaster_wall', .7, tint, mono=1., nor=.7, rough=.95)}[surface]()
    box((6, 4, .04), (0, 0, -.02), M, 0); cam = bpy.data.cameras.new('c'); cam.sensor_width = 36; D = 6.0; cam.lens = 36 * D / 3.2; o = bpy.data.objects.new('c', cam); S.collection.objects.link(o); o.location = (0, 0, D); S.camera = o
    def area(loc, size, e, col):
        l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.color = col; l.shape = 'RECTANGLE'; l.size, l.size_y = size; q = bpy.data.objects.new('a', l); S.collection.objects.link(q); q.location = loc; q.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    area((-3.6, 2.6, 3.2), (.9, .9), 560, (1, .89, .74)); area((2.6, -1.8, 4.2), (3, 2.4), 110, (.93, .96, 1))
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.94, .95, 1, 1); bg.inputs[1].default_value = .62


def lie(f, x, y, h, turn=0.): o = garment(f, 0, 0, 0, h); o.location = (x, y, .012); o.rotation_euler = (-math.pi / 2, 0, turn); return o
def sheetp(x, y, w, h, turn=0., m=None, z=.002): return rbox((w, h, .0022), (x, y, z), m or PAPER(), .0006, 1, (0, 0, turn))
def phone(x, y, turn=0.): rbox((.155, .315, .016), (x, y, .010), INK(), .007, 5, (0, 0, turn)); rbox((.143, .300, .002), (x, y, .0188), WHITE(), .005, 4, (0, 0, turn))
def tapeo(x, y, r=.075): cyl(r, .05, (x, y, .025), CREAM(), (0, 0, 0), .004); cyl(r * .62, .052, (x, y, .0255), KRAFT(), (0, 0, 0), .003); cyl(r * .52, .054, (x, y, .0262), plain('hole', (.10, .07, .05), .9), (0, 0, 0), .001)
def pen(x, y, turn, m=None): o = cyl(.0085, .20, (x, y, .010), m or FOREST(), (0, 0, 0), .002, 32); o.rotation_euler = (0, math.pi / 2, turn); return o
def tag(x, y, turn=0., m=None): sheetp(x, y, .085, .15, turn, m or KRAFT(), .003); rbox((.012, .012, .004), (x - math.sin(turn) * .058, y + math.cos(turn) * .058, .005), BRASS(), .003, 3)
def parcel(x, y, w, d, h, turn=0., lab=True):
    c = carton(w, d, h, (x, y, 0), turn); t = h + .0015; lab and rbox((w * .36, d * .34, .0014), (x + math.cos(turn) * w * .2 - math.sin(turn) * d * .16, y + math.sin(turn) * w * .2 + math.cos(turn) * d * .16, t + .001), PAPER(), .0004, 1, (0, 0, turn)); return c


def lay():
    if STATE == 'storefront': flat('linen', (.80, .66, .60)); lie('f_kurta', -1.30, .28, .92, .10); lie('f_denim', 1.30, .34, .72, -.12); phone(1.27, -.50, -.10); [sheetp(-1.36 + q * .055, -.60 + q * .02, .16, .16, .2 * q - .2, (NAVY, OAT, SAGE, RUST)[q](), .003 + q * .006) for q in range(4)]; pen(-1.02, -.70, .5); prop('potted_plant_01', (1.62, -.86, 0), .55, .4)
    if STATE == 'marketplaces': flat('oak', (.96, .96, .96)); [stack(-1.40 + (q % 3) * .115, .58 - (q // 3) * .13, 0, 4 + (q * 5) % 9, .046) for q in range(8)]; folded((-1.36, -.42, 0), .36, [NAVY(), OAT(), RUST()], 3, .40, .05, .08); parcel(1.34, .50, .40, .34, .22, -.10); parcel(1.36, -.44, .32, .30, .18, .16); [tag(1.02 + q * .05, .74 - q * .02, .3 - q * .25) for q in range(2)]; pen(-1.08, -.74, -.4, BRASS())
    if STATE == 'quick-commerce': flat('plaster', (.74, .78, .66)); [prop(n, (x, y, 0), s, r) for n, x, y, s, r in (('food_apple_01', -1.42, .62, .11, 0), ('food_apple_01', -1.27, .70, .10, 2), ('lemon', -1.40, .44, .10, 1), ('food_avocado_01', -1.24, .52, .13, .6), ('food_lime_01', -1.12, .72, .085, 3), ('food_pears_asian_01', -1.44, -.52, .12, 1), ('yellow_onion', -1.28, -.62, .11, 2), ('lemon', -1.42, -.72, .10, 0), ('sweet_potato', 1.34, -.62, .24, .8), ('food_apple_01', 1.12, -.74, .11, 1), ('food_lime_01', 1.46, -.40, .085, 0))]; parcel(1.34, .42, .42, .46, .30, .06); phone(-1.33, .02, .14)
    if STATE == 'b2b': flat('plaster', (.62, .68, .72)); [parcel(-1.42 + (q % 2) * .02, .62 - q * .40, .36, .36, .26, (.03, -.04, .05, 0)[q]) for q in range(4)]; [parcel(1.40, .60 - q * .42, .38, .38, .22 + q * .03, (-.05, .04, -.02)[q]) for q in range(3)]; tapeo(1.06, -.72); pen(1.05, .72, .7)
    if STATE == 'pos': flat('marble', (1.0, .93, .88)); folded((-1.34, .40, 0), .40, [NAVY(), NAVY()], 2, .46, .05, .06); rbox((.17, .33, .035), (1.36, .44, .019), INK(), .02, 7, (0, 0, -.12)); rbox((.135, .12, .003), (1.348, .525, .0375), WHITE(), .006, 3, (0, 0, -.12)); [rbox((.032, .022, .006), (1.315 + (q % 3) * .044 + (q // 3) * -.004, .41 - (q // 3) * .034, .038), plain('keys', (.30, .31, .30), .5), .004, 3, (0, 0, -.12)) for q in range(9)]; [stack(1.20 + (q % 3) * .115, -.52 - (q // 3) * .12, 0, 3 + (q * 3) % 5, .044) for q in range(6)]; cyl(.062, .16, (-1.40, -.50, .063), PAPER(), (0, math.pi / 2, .3), .004); sheetp(-1.26, -.62, .15, .30, .3)
    if STATE == 'clienteling': flat('linen', (.72, .64, .72)); lie('f_dress', -1.32, .20, .96, .08); lie('f_stripe', 1.32, .30, .74, -.10); lie('g_bag', 1.30, -.50, .40, .06); [sheetp(-1.30 + q * .03, -.62 + q * .02, .26, .17, .12 * q - .1, None, .003 + q * .003) for q in range(3)]; pen(-1.06, -.62, .9, BRASS())
    if STATE == 'endless-aisle': flat('plaster', (.68, .71, .56)); [folded((x, y, 0), .40, [ROSE()], 2 + q % 2, .44, .05, t) for q, (x, y, t) in enumerate(((-1.34, .50, .05), (-1.36, -.34, -.06), (1.36, .46, -.04), (1.34, -.40, .07)))]; [tag(-1.02 + q * .035, .74, .2 * q, OAT()) for q in range(3)]; tapeo(1.02, -.74, .06)
    if STATE == 'self-checkout': flat('plaster', (.66, .76, .71)); prop('wicker_basket_01', (-1.32, .34, 0), .62, 1.57); [folded((-1.32 + dx, .34 + dy, .10), .17, [c()], 2, .17, .04) for dx, dy, c in ((-.09, .10, NAVY), (.10, .10, OAT), (-.09, -.10, PINE), (.10, -.10, ROSE))]; phone(1.34, .42, -.10); lie('g_sneakers', 1.30, -.42, .36, .1); lie('g_cream', -1.30, -.56, .24, -.1); [tag(1.06 + q * .06, -.72, .4 - q * .3) for q in range(2)]
    if STATE == 'oms': flat('plaster', (.64, .69, .72)); parcel(-1.36, .46, .44, .38, .22, .06); parcel(-1.30, -.10, .28, .26, .16, -.14); parcel(1.36, .30, .38, .44, .20, -.05); ball(.085, (1.30, -.40, .045), BRASS(), .9); cyl(.10, .014, (1.30, -.40, .007), OAKD()); cyl(.014, .03, (1.30, -.40, .125), BRASS()); [sheetp(-1.32 + q * .035, -.62 + q * .03, .20, .28, .14 * q - .15, None, .003 + q * .003) for q in range(4)]; pen(1.12, -.72, .4)
    if STATE == 'wms': flat('plaster', (.24, .36, .30)); parcel(-1.36, .50, .42, .42, .28, .04); bin1(-1.36, -.36, 0, .42, .20, .52, plain('bin1', (.30, .37, .30), .6, bump=.15)); folded((-1.36, -.36, .02), .30, [NAVY(), OAT(), RUST()], 4, .40, .045); rbox((.15, .36, .035), (1.36, .44, .019), INK(), .016, 7, (0, 0, -.10)); rbox((.122, .20, .003), (1.366, .495, .0375), WHITE(), .006, 3, (0, 0, -.10)); tapeo(1.12, .74, .08); parcel(1.38, -.40, .36, .32, .20, .10)
    if STATE == 'tms': flat('stone', (.86, .86, .84)); van((-1.36, .42, 0), .66, math.pi / 2 + .02); van((1.36, -.22, 0), .66, -math.pi / 2); [rbox((.022, .22, .002), (1.36, .30 + q * .34, .002), CREAM(), 0, 1) for q in range(3)]; [rbox((.022, .22, .002), (-1.36, -.24 - q * .34, .002), CREAM(), 0, 1) for q in range(2)]; parcel(1.10, .66, .20, .18, .13, .2); parcel(-1.08, -.70, .22, .18, .13, -.15)
    if STATE == 'shipping': flat('oak', (.90, .92, .95)); parcel(-1.36, .46, .44, .36, .24, -.05); parcel(-1.32, -.18, .30, .28, .17, .12); parcel(-1.38, -.66, .20, .18, .12, -.1); tapeo(1.40, .62, .09); cyl(.10, .11, (1.36, .16, .055), PAPER(), (0, 0, 0), .004); cyl(.036, .112, (1.36, .16, .056), KRAFT(), (0, 0, 0), .002); [sheetp(1.34 + q * .03, -.50 + q * .03, .22, .32, .10 * q - .12, None, .003 + q * .003) for q in range(3)]; pen(1.08, -.74, .6, BRASS())


MORE['lay'] = lay


# an empty counter in the page's own colour: the three screens stand on it
def bare():
    room({'storefront': (.80, .64, .58), 'quick-commerce': (.60, .67, .54), 'pos': (.78, .57, .46), 'endless-aisle': (.60, .63, .46), 'self-checkout': (.56, .68, .63), 'tms': (.68, .665, .60)}[STATE], .46, 'marble' if STATE in ('pos', 'self-checkout') else 'oak'); Z = .46
    if STATE == 'storefront': prop('potted_plant_02', (-1.42, -.20, Z), .40, .5); prop('ceramic_vase_01', (1.46, -.22, Z), .26)
    if STATE == 'quick-commerce': prop('wicker_basket_01', (1.36, -.26, Z), .40, 0.); [prop(n, (1.24 + (i % 3) * .10, -.30 + (i // 3) * .09, Z + .08), s, i * 1.4) for i, (n, s) in enumerate((('food_apple_01', .09), ('lemon', .08), ('food_avocado_01', .10), ('food_lime_01', .075), ('food_apple_01', .09)))]; prop('food_apple_01', (-1.40, -.34, Z), .09, 1)
    if STATE == 'pos': folded((-1.38, -.30, Z), .26, [NAVY(), OAT()], 2, .24, .05); prop('potted_plant_04', (1.42, -.20, Z), .28, .4)
    if STATE == 'endless-aisle': folded((1.38, -.28, Z), .27, [ROSE()], 3, .25, .05); prop('potted_plant_04', (-1.42, -.20, Z), .30, .4)
    if STATE == 'self-checkout': paperbag((1.40, -.26, Z), .24, .14, .30, plain('bagg', (.022, .072, .050), .7, bump=.2)); prop('potted_plant_02', (-1.42, -.20, Z), .34, .5)
    if STATE == 'tms': carton(.28, .22, .18, (1.38, -.28, Z), .1, True); carton(.20, .18, .12, (1.37, -.28, Z + .18), -.14); carton(.24, .20, .14, (-1.42, -.28, Z), -.1, True)


MORE['bare'] = bare


_lay = lay
def lay():
    if STATE == 'industries': flat('linen', (.80, .70, .62)); lie('f_dress', -1.32, .22, .92, .07); prop('ceramic_vase_02', (-1.40, -.64, 0), .24); [jar(1.22 + q * .15, .60 - (q % 2) * .16, 0, .052, .09 + q * .03, plain(f'j{q}', c, .3, coat=.6), BRASS()) for q, c in enumerate(((.20, .065, .015), (.72, .69, .62), (.45, .20, .13)))]; phone(1.34, .02, -.12); [prop(n, (x, y, 0), s, q) for q, (n, x, y, s) in enumerate((('food_apple_01', 1.24, -.56, .12), ('lemon', 1.40, -.48, .10), ('food_avocado_01', 1.34, -.70, .13)))]; return
    if STATE == 'customers': flat('oak', (.92, .94, .96)); phone(-1.36, .46, .10); phone(-1.18, .40, -.06); [sheetp(-1.34 + q * .03, -.40 + q * .03, .30, .40, .10 * q - .1, None, .003 + q * .003) for q in range(3)]; rbox((.46, .32, .016), (1.34, .44, .010), STEEL(), .02, 5, (0, 0, -.06)); rbox((.40, .13, .002), (1.336, .49, .019), INK(), .006, 3, (0, 0, -.06)); rbox((.14, .09, .002), (1.346, .345, .019), plain('pad', (.42, .43, .43), .4), .006, 3, (0, 0, -.06)); cyl(.075, .10, (1.36, -.36, .05), CREAM(), (0, 0, 0), .006); cyl(.066, .003, (1.36, -.36, .099), plain('tea', (.10, .04, .015), .15, coat=1.), (0, 0, 0), 0); pen(1.12, -.66, .6, BRASS()); prop('potted_plant_04', (-1.44, -.86, 0), .30, .3); return
    if STATE == 'demo': flat('plaster', (.78, .69, .54)); cyl(.080, .10, (-1.36, .54, .05), CREAM(), (0, 0, 0), .006); cyl(.070, .003, (-1.36, .54, .099), plain('tea', (.10, .04, .015), .15, coat=1.), (0, 0, 0), 0); rbox((.30, .42, .03), (-1.32, -.12, .015), FOREST(), .008, 4, (0, 0, .08)); rbox((.022, .42, .032), (-1.20, -.11, .016), BRASS(), .002, 2, (0, 0, .08)); pen(-1.05, -.36, 1.3, BRASS()); lie('f_navy', 1.34, .34, .60, -.08); [tag(1.14 + q * .06, -.12, .3 - q * .2) for q in range(2)]; parcel(1.36, -.54, .34, .30, .18, .08); return
    _lay()


_bare = bare
def bare():
    if STATE == 'models': room((.70, .65, .54), .46); Z = .46; [stack(1.36 + (q % 2) * .09, -.30 + (q // 2) * .08, Z, 14 - q * 3, .036) for q in range(4)]; carton(.24, .20, .14, (-1.42, -.28, Z), -.1, True); return
    _bare()


MORE['lay'] = lay; MORE['bare'] = bare
