# The first screen of every page: its own set (studio/ads.py, studio6.py, studio6b.py) with one object that works (src/sub.js, src/riv.js). Figures follow brand.py and are samples
from home import *
import home
def places(n): return json.loads(rd(DATA + f'places/{n}.json'))
bx = lambda b, dx=0, dy=0, dw=0, dh=0: f'left:{(b[0] - dx) * 100:.3f}%;top:{(b[1] - dy) * 100:.3f}%;width:{(b[2] + dw) * 100:.3f}%;height:{(b[3] + dh) * 100:.3f}%'
CUT = json.loads(rd(DATA + 'cuts.json'))
def inn(q, c): return f'left:{(q[0] - c[0]) / c[2] * 100:.2f}%;top:{(q[1] - c[1]) / c[3] * 100:.2f}%;width:{q[2] / c[2] * 100:.2f}%;height:{q[3] / c[3] * 100:.2f}%'   # a place inside another
def cell(n, b): x, y, w, h = b; return f'{bx(b)};--bw:{100 / w:.2f}%;--bh:{100 / h:.2f}%;--bx:{x / (1 - w) * 100:.3f}%;--by:{y / (1 - h) * 100:.3f}%'   # a window onto the full version of the picture, lying exactly over its place
sld = lambda t, lo, hi, v, a='': f'<label class="sld"><span>{t}</span><b class="val num"></b><input type="range" min="{lo}" max="{hi}" value="{v}"{a}></label>'
opts6 = lambda c, L, on=0, a='': f'<div class="opt6 {c}" role="group" aria-label="{a}">' + ''.join(f'<button type="button" aria-pressed="{"true" if k == on else "false"}">{x}</button>' for k, x in enumerate(L)) + '</div>'
N6 = lambda t='': f'<p class="note6" aria-live="polite">{t}</p>'
data6 = lambda x: f'<script type="application/json" class="data6">{json.dumps(x)}</script>'
quiet = lambda t, h: f'<a class="btn q" href="{h}">{t}</a>'
two = lambda q='': f'<div class="cta">{LAUNCH}{q}</div>'
ALT6 = {'placements': 'A large phone on a stand on an oak counter, beside a tray of printed cards', 'earnings': 'Three oak payout boxes on a counter, each under a brass pipe', 'campaign-review': 'A large clock above an oak counter', 'wallet': 'A wooden pallet of cartons, one for every sixty thousand impressions', 'conversions': 'A screen, a card reader and a large cursor on a marble counter', 'campaign-posting': 'A brass rail over a green bench, with ads hanging from it', 'statistics': 'An oak shelf with piles of printed cards in twelve compartments', 'preflight': 'A basket of printed ads, a screen with a scanner and a green bag', 'live-delivery': 'Three oak cabinets with green drop boxes, an ad standing in each', 'websites': 'A rack with twenty-one labelled trays of pages and a handheld scanner', 'campaign-reports': 'A parcel on a round-faced scale beside a label printer'}


def s_posting(J):
    G = [{'n': 'For visits, start with a picture and a clear button. Tap an ad to put it in the plan.', 'p': [('a_cafe', 'Display', '300 x 250', 'Beside the story'), ('a_native', 'Native', '1.91:1', 'In the feed'), ('a_story', 'Story', '9:16', 'On phones'), ('a_social', 'Social bar', 'Floating', 'On the page')]},
         {'n': 'For leads, short words and a form. Push reaches people at the right hour.', 'p': [('a_ledger', 'Story', '9:16', 'On phones'), ('a_display', 'Display', '300 x 250', 'Beside the story'), ('a_push', 'Push', 'Text', 'In the browser'), ('a_landing', 'Lead form', 'Loads', 'After the tap')]},
         {'n': 'For sales, show the product and take people straight to it.', 'p': [('a_serum', 'Story', '9:16', 'On phones'), ('a_native', 'Native', '1.91:1', 'In the feed'), ('a_landing', 'Landing page', 'Loads', 'After the tap'), ('a_grocer', 'Poster', '3:4', 'In the feed')]},
         {'n': 'For awareness, be seen often and say one thing.', 'p': [('a_video', 'Video', '16:9', 'In the page'), ('a_story', 'Story', '9:16', 'On phones'), ('a_cafe', 'Display', '300 x 250', 'Beside the story'), ('a_pop', 'Popunder', 'A page', 'Behind the window')]}]
    ov = ''.join(f'<div class="hk6" style="{bx(J[f"h{i}"])}"></div>' for i in range(4)) + data6(G)
    return ov, '<div class="who6"><i aria-hidden="true">CR</i><p><b>Corner Roast</b><span>Store opening, Delhi and Mumbai</span></p></div><h3>What should it do?</h3>' + opts6('occ', ('Visits', 'Leads', 'Sales', 'Awareness'), 0, 'Goal') + N6()


def s_preflight(J):
    G = [['a_serum', 'Serum launch', 'Story', 1], ['a_story', 'Shoe launch', 'Story', 1], ['a_ledger', 'Free trial', 'Story', 1], ['a_native', 'Serum launch', 'Native', 1], ['a_display', 'Free trial', 'Display', 0], ['a_grocer', 'Weekly box', 'Poster', 1]]
    b, s, g = J['basket'], J['scan'], J['bag']; path = [[b[0] + b[2] / 2, b[1] + b[3] * .5], [s[0] + s[2] / 2, s[1] + .01], [g[0] + g[2] / 2, g[1] + .06]]
    ov = '<div class="in6">' + ''.join(f'<img class="pc6" src="art/s_sc{i}.webp" alt="" style="{bx(CUT["sc"][i])}">' for i in range(6)) + f'</div><div class="scr6" style="{bx(J["screen"])}"><p class="th6"><b>Pre-flight</b><span class="cnt6 num"></span></p><ul class="list6"></ul><p class="ft6"><span>Checks passed</span><b class="tot6 num"></b></p><div class="ok7"><div class="rc7"><p class="b7"><span>Ready</span><span class="tot7">6 of 6</span></p><hr><p><span>Size</span><span>Fits</span></p><p><span>Format</span><span>Right</span></p><p><span>Policy</span><span>Clear</span></p><p><span>Landing page</span><span>Opens</span></p></div></div></div><i class="ray6" style="left:{s[0] * 100:.2f}%;top:{(s[1] - .10) * 100:.2f}%;width:{s[2] * 100:.2f}%;height:11%"></i>' + data6(G)
    return ov, '<h3>Six ads, four checks each</h3>' + N6() + '<button type="button" class="btn scan6">Check the next ad</button><ul class="trio6"><li><b>Size</b>against the slot</li><li><b>Policy</b>word by word</li><li><b>Page</b>it has to open</li></ul>', path


def s_reports(J):
    tick = ''.join(f'<line x1="50" y1="6" x2="50" y2="{12 if i % 5 == 0 else 9}" transform="rotate({-150 + i * 6} 50 50)"/>' for i in range(51)); nums = ''.join(f'<text x="{50 + 31.5 * math.sin(math.radians(-150 + i * 60)):.2f}" y="{50 - 31.5 * math.cos(math.radians(-150 + i * 60)) + 2.4:.2f}">{i}</text>' for i in range(6)); s = list(J['slot']); s[1] -= s[3] / 2
    ov = f'<div class="dial6 kgs" style="{bx(J["dial"])}"><svg viewBox="0 0 100 100" aria-hidden="true"><g class="tk">{tick}</g><g class="nm6">{nums}</g><g class="ndl"><path d="M50 60 L48.500 46 L50 10 L51.500 46Z"/><circle cx="50" cy="50" r="3.200"/></g></svg><p class="mid"><b class="kg6 num"></b><span>lakh</span></p></div><div class="lo6" style="{bx(s)}"><div class="lbl6"><b class="lz"></b><span class="lw"></span><span class="lt"></span><i aria-hidden="true"></i></div></div>'
    return ov, sld('Impressions delivered', 1, 50, 6) + '<div class="zn6" role="group" aria-label="Format">' + ''.join(f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}"><b>{a}</b><span>{b}</span><em class="num"></em></button>' for k, (a, b) in enumerate((('Native', f'CPM {R}22.25'), ('Popunder', f'CPM {R}19.50'), ('Social bar', f'CPM {R}18.00')))) + '</div><button type="button" class="btn prt6">Print the report</button>'


PAGES21 = ['Home', 'News', 'City', 'Sport', 'Food', 'Film', 'Jobs'] + [f'Story {k}' for k in range(1, 8)] + [f'Guide {k}' for k in range(1, 8)]
def s_websites(J):
    ov = '<svg viewBox="0 0 1600 900" aria-hidden="true"><path/></svg>' + ''.join(f'<div class="bn6" data-n="{PAGES21[i]}" style="{bx(J[f"c{i}"])}"><em style="{inn(J[f"l{i}"], J[f"c{i}"])}">{PAGES21[i]}</em></div>' for i in range(21)) + '<i class="wk7" aria-hidden="true"></i>' + data6({'r': [list(range(7)) + list(range(13, 6, -1)) + list(range(14, 21)), [0, 3, 5, 6, 12, 10, 14, 15, 19]]}) + f'<div class="hnd6" style="{bx(J["hand"])}"><small>Opening</small><b></b><span></span></div>'
    return ov, '<h3>dailynews.com, checked</h3>' + opts6('rls', ('Every page', 'Pages with a slot'), 1, 'Which pages') + '<div class="rw6 mt6"><p class="big6"><span>Opened</span><b class="mtr num">9</b></p><p class="big6"><span>Tag found</span><b class="min6 num">9</b></p><p class="hh6"><span></span><b></b></p></div>' + N6()


def s_placements(J):
    ad = lambda k, f, id_, c='': f'<section class="bk slt {c}" data-p="{k}"><div><p class="spn"><span>Sponsored</span><em>{id_}</em></p><img src="media/{f}.webp" alt=""><i>Waiting for an ad</i></div></section>'
    st = lambda f, h, t: f'<article class="sty"><i style="background-image:url(media/{f}.webp)"></i><div><b>{h}</b><span>{t}</span></div></article>'
    ov = f'<div class="phn" style="{bx(J["phone"])}"><div class="hd6"><b>The Daily News</b><i aria-hidden="true"></i></div><div class="pg">' + ad('banner', 'a_banner', 'pl-2041') + '<h4>This morning</h4><div class="led6"><i style="background-image:url(media/st_city.webp)"></i><b>The last tram line gets a second life</b><span>City, 4 minutes</span></div>' + ad('native', 'a_native', 'pl-2042') + st('st_food', 'Where to eat before nine', 'Food, 3 minutes') + st('st_work', 'The desk that folds away', 'Work, 2 minutes') + st('st_tech', 'A quieter keyboard', 'Tech, 2 minutes') + '</div>' + ad('push', 'a_push', 'pl-2044', 'flt top') + ad('social', 'a_social', 'pl-2043', 'flt') + '</div>'
    return ov, '<h3>Where may an ad stand?</h3><div class="opt6 pcs" role="group" aria-label="Slots">' + ''.join(f'<button type="button" data-p="{k}" aria-pressed="{"true" if i < 2 else "false"}">{n}</button>' for i, (k, n) in enumerate((('banner', 'Header banner'), ('native', 'Native in the feed'), ('social', 'Social bar'), ('push', 'Push')))) + f'</div><div class="rw6">{N6("Two slots, both filled.")}<button type="button" class="btn q sell">Empty the slots</button></div>'


WEEKS = [[96, 108, 99, 107.2], [118, 139, 152, 156.3], [0, 62, 98, 110]]
def s_statistics(J):
    Q = [v for r in WEEKS for v in r]
    ov = ''.join(f'<div class="cl6" data-q="{q}" style="{bx(J[f"c{i}"])}"><i class="pl8" style="{inn(CUT["pile"][i], J[f"c{i}"])}"><i class="gm6" style="background-position:{(i % 4) * 33.333:.2f}% {(i // 4) * 50}%"></i></i><em></em></div>' for i, q in enumerate(Q)) + ''.join(f'<p class="rowt" style="left:{(J["c0"][0] + .004) * 100:.2f}%;top:{(J[f"c{r * 4}"][1] + .016) * 100:.2f}%"><b>{a}</b><span>{b}</span></p>' for r, (a, b) in enumerate((('Header', 'Banner'), ('Feed', 'Native'), ('Social bar', 'Floating'))))
    return ov, '<h3>Which week?</h3>' + opts6('szs', ('Week 1', 'Week 2', 'Week 3', 'Week 4'), 3, 'Week') + N6() + '<div class="rw6"><p class="big6"><span>That week</span><b class="tot6 num"></b></p><p class="big6"><span>The month</span><b class="num">' + R + '1,245.50</b></p></div>'


def s_earnings(J):
    W = ('In the feed', 'Header', 'Social bar'); D = ('Native', 'Banner', 'Floating')
    ov = ''.join(f'<div class="pl6" style="{bx(J[f"r{i}"], .004, .06, .008, .06)}">' + '<i class="col"></i>' * 5 + f'</div><div class="bx6" data-fall="{(J[f"b{i}"][1] - J[f"p{i}"][1]) / J[f"b{i}"][3]:.3f}" style="{bx(J[f"b{i}"])}"><p class="tag6"><span>{W[i]}</span><b class="num"></b><em>{D[i]}</em></p></div>' for i in range(3))
    return ov, sld('Impressions this month', 100, 4000, 1842) + '<div class="rw6"><p class="big6"><span>Your balance</span><b class="tot6 num"></b></p><p class="note6">Three slots on one site. Each pays its own rate.</p></div>'


def s_review(J):
    tick = ''.join(f'<line x1="50" y1="{4.5 if i % 5 else 4}" x2="50" y2="{6.5 if i % 5 else 9}" transform="rotate({i * 6} 50 50)"/>' for i in range(60)); nums = ''.join(f'<text x="{50 + 27.5 * math.sin(i * math.pi / 6):.2f}" y="{50 - 27.5 * math.cos(i * math.pi / 6) + 1.7:.2f}">{i * 5 or 60}</text>' for i in (0, 3, 9))
    ov = f'<div class="dial6" style="{bx(J["dial"])}"><svg viewBox="0 0 100 100" aria-hidden="true"><g class="tk">{tick}</g><circle class="tr" cx="50" cy="50" r="38"/><g transform="rotate(-90 50 50)"><circle class="arc a1" cx="50" cy="50" r="38"/><circle class="arc a2" cx="50" cy="50" r="38"/><circle class="arc a3" cx="50" cy="50" r="38"/></g><g class="nm6">{nums}</g><g class="hnd"><path d="M50 56 L48.700 30 L50 8.500 L51.300 30Z"/><circle cx="50" cy="50" r="2.600"/></g></svg><p class="mid"><b class="num"></b><span></span></p></div>'
    return ov, sld('Campaigns before yours', 0, 10, 2) + '<ul class="key6"><li class="k1"><b>4 min</b>Each one before</li><li class="k2"><b>4 min</b>Reading yours</li><li class="k3"><b>1 min</b>The answer</li></ul><p class="note6 out" aria-live="polite"></p>'


def s_delivery(J):
    ov = ''.join(f'<div class="sl6" style="{bx(J[f"b{i}"])}"><p><b>{a}</b><span>{b}</span></p><em style="top:{(J[f"l{i}"][1] - J[f"b{i}"][1]) / J[f"b{i}"][3] * 100:.1f}%"></em></div>' for i, (a, b) in enumerate((('Serum launch', 'Native, two cities'), ('Free trial', 'Display, Delhi'), ('Shoe launch', 'Video, everywhere')))) + '<div class="slip6"><span>dailynews.com</span><b></b><span class="where6"></span></div>'
    return ov, '<h3>A page opens in</h3>' + opts6('cty', ('Mumbai', 'Delhi', 'Pune'), 0, 'City') + '<h3>and has a slot for</h3>' + opts6('rls', ('Native', 'Display', 'Video'), 0, 'Format') + N6()


def s_wallet(J):
    ov = ''.join(f'<i class="ctn" style="{cell("b2b", J[f"c{i}"])}"></i>' for i in range(36)) + f'<div class="clip6" style="{bx(J["note"])}"><b>Corner Roast</b><span>Advertiser</span><hr><span>In the wallet</span><b>{R}48,704.16</b><span>of {R}50,000 added</span></div>'
    return ov, sld('Add to the wallet', 1, 100, 60) + f'<div class="tier"><span><b>From {R}500</b>A first try</span><span><b>From {R}5,000</b>A weekend</span><span><b>From {R}25,000</b>A launch</span></div><div class="rw6"><p class="big6"><span>Pays for about</span><b class="tot6 num"></b></p>{N6()}</div>'


def s_conversions(J):
    I = [('a_landing', 'Order', R + '1,240'), ('a_ledger', 'Sign-up', 'Free trial'), ('a_cafe', 'Booking', 'Table for two')]
    ov = f'<div class="till6" style="{bx(J["screen"])}"><p class="th6"><b>Waiting</b><span>Click c-8841</span></p><div class="bk6"><span>The tap, 11:12</span><img src="media/a_native.webp" alt=""><b>Native</b><em>Mumbai</em></div><i class="ar6" aria-hidden="true"></i><div class="bk6 go6"><span>What came after</span><div class="swp" role="group" aria-label="What came after">' + ''.join(f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}"><img src="media/{f}.webp" alt=""><b>{n}</b><em>{p}</em></button>' for k, (f, n, p) in enumerate(I)) + f'</div></div><p class="ft6"><span>Conversions</span><b class="due num">17</b></p></div><div class="rdr6" style="{bx(J["reader"])}"><b class="num"></b><span></span></div>'
    return ov, '<h3>A tap, then an order</h3><p class="lead6">Your shop calls one link when the <b class="home6"></b> is made. The click ID says which ad it was.</p><button type="button" class="btn done6">Send the postback</button><ul class="log6"><li><b>+1</b><span class="out6"></span> counted for Native, Mumbai</li><li><b>' + R + '72</b>is what each one costs now</li></ul>'


BUILD = {'campaign-posting': s_posting, 'preflight': s_preflight, 'campaign-reports': s_reports, 'websites': s_websites, 'placements': s_placements, 'statistics': s_statistics, 'earnings': s_earnings, 'campaign-review': s_review, 'live-delivery': s_delivery, 'wallet': s_wallet, 'conversions': s_conversions}
OPEN = {'campaign-posting': 'Try the builder', 'targeting': 'Try it in the console', 'preflight': 'Open the ad tester', 'campaign-reports': 'Open the reports', 'websites': 'Add your website', 'placements': 'Create a placement', 'statistics': 'Open the statistics', 'earnings': 'Open the earnings', 'campaign-review': 'Open the queue', 'live-delivery': 'Open the traffic chart', 'wallet': 'Open the wallet', 'conversions': 'Set up tracking'}


def hero6(s):
    """the set, the object, and the words: name, line, one sentence, the control, two buttons"""
    n, g, line, h, lead, *_ = PR[s]; k = TK[s]; cta = f'<div class="cta"><a class="btn" href="{APP[s]}">{OPEN[s]}</a><a class="btn q" href="#screen">See the screen</a></div>'
    if s == 'targeting':
        pic = f'<div class="cam6" data-ground=\'{json.dumps(home.G1)}\'>' + px('town', 'A miniature city seen from above, with a circle drawn around a shop', lazy=False) + '<svg viewBox="0 0 1600 900" aria-hidden="true"><path class="rad0"/><path class="rad"/></svg><div class="pns" aria-hidden="true"></div></div>'
        ctl = '<div class="ctl">' + sld('Radius around the shop', 1, 50, 25) + f'<div class="rw6"><p class="big6"><span>Area covered</span><b class="tot6 num"></b></p>{N6()}</div></div>'
        HX['hero.t'] = (n + '.', line, lead); return scene('sg sg-tms sg-target', pic, sheet('hero.t', ctl + cta, 'h1'), '', '', 'data-set6="target"')
    J = places(k); ov, ctl, *path = BUILD[s](J); empty = s in ('wallet', 'statistics', 'preflight')
    pic = px('s_' + k + ('_empty' if empty else ''), ALT6[s], lazy=False) + f'<div class="ov"{f" data-path=" + chr(39) + json.dumps(path[0]) + chr(39) if path else ""}{f" style=" + chr(34) + "--full:url(art/x_s_" + k + "_m.webp)" + chr(34) if empty else ""}>{ov}</div>'
    return scene(f'sg sg-{k} g6-{g}', pic, f'<div class="say" data-w><h1>{e(n)}. <span>{e(line)}</span></h1><p class="lead">{e(lead)}</p><div class="ctl card">{ctl}</div>{cta}</div>', '', '', f'data-set6="{s}"')


# ================================================================ the other pages
def words(h, s, lead, ctl, cta): return f'<div class="say" data-w><h1>{h}' + (f' <span>{s}</span>' if s else '') + f'</h1><p class="lead">{lead}</p>{ctl}{cta}</div>'
NM6 = {'wall': 'Tools', 'trades': 'Advertisers', 'panels': 'Consoles', 'blocks': 'Publishers', 'tray': 'Features', 'binders': 'On top', 'studio': 'About', 'agenda': 'Contact', 'flap': 'Live board', 'formats': 'Ad formats'}
def lead_scene(name, cls, pic, ov, w, i='', full=''): return scene(f'sg sg-{cls}', pic + f'<div class="ov"{f" style=" + chr(34) + "--full:url(art/x_s_" + full + "_m.webp)" + chr(34) if full else ""}>{ov}</div>', w, '', i, f'data-set6="{name}" data-n="{NM6[name]}"')

# ---- tools: the shelf of twelve; a need points at the ones that answer it
NEEDS = [('Show all', '', 'Twelve tools on one set of numbers. Open any of them.'), ('I have an ad', 'campaign-posting targeting preflight wallet', 'Write it, place it, test it and fund it.'), ('I have a website', 'websites placements statistics earnings', 'Prove it is yours, make a slot and watch it earn.'), ('Is it working?', 'campaign-reports conversions statistics', 'Views, taps, and what came after.'), ('Is it safe?', 'preflight campaign-review websites', 'Four checks, then a person.'), ('Where is the money?', 'wallet earnings campaign-reports', 'In, out, and what is left.')]
SH6 = {'campaign-posting': 'Campaigns', 'preflight': 'Pre-flight', 'campaign-reports': 'Reports', 'earnings': 'Earnings', 'campaign-review': 'Review', 'conversions': 'Conversions', 'placements': 'Placements'}
def tools1():
    J = places('wall')
    ov = ''.join(f'<a class="ob6" href="{s}.html" data-s="{s}" style="{bx(J[f"c{i}"])}"><b style="top:{(J[f"l{i}"][1] - J[f"c{i}"][1]) / J[f"c{i}"][3] * 100:.2f}%;height:{J[f"l{i}"][3] / J[f"c{i}"][3] * 100:.2f}%"><span>{SH6.get(s, e(PR[s][0]))}</span></b></a>' for i, s in enumerate(PR))
    ctl = '<div class="ctl card"><h3>What brings you here?</h3><div class="opt6 nds" role="group" aria-label="What brings you here">' + ''.join(f'<button type="button" data-v="{v}" data-t="{e(t)}" aria-pressed="{"true" if k == 0 else "false"}">{n}</button>' for k, (n, v, t) in enumerate(NEEDS)) + f'</div><p class="note6" aria-live="polite">{e(NEEDS[0][2])}</p></div>'
    return lead_scene('wall', 'explore', px('s_wall', 'An oak shelf with twelve objects on it, one for each tool', lazy=False), ov, words('Twelve tools,', 'one exchange.', 'Four for advertisers, four for publishers, four that connect them.', ctl, two(quiet('See the screens', '#admin'))))

# ---- advertisers: one table, dressed for the trade
TX = {'fashion': 'Show the piece, name the day. A sale that ends on Sunday says so.', 'beauty': 'One product, one promise, two headlines to test.', 'electronics': 'Free trials and sign-ups, with the cost of each.', 'grocery': 'A tight radius and the right hour beat a wide reach.', 'wholesale': 'Several clients, one wallet, a CSV for each of them.'}
TAB = {'fashion': 'Fashion', 'beauty': 'Beauty', 'electronics': 'Apps', 'grocery': 'Food', 'wholesale': 'Agencies'}
def trades1():
    L = []; ALT = {'fashion': 'A rail and folded knits', 'beauty': 'Bottles and jars on marble', 'electronics': 'A laptop, a phone, a speaker and headphones', 'grocery': 'Baskets of fruit and vegetables', 'wholesale': 'Cartons on a pallet'}
    for k, (a, b, *_) in enumerate(IND):
        J = places('trades_' + a); x = ''
        if a == 'electronics': x = f'<div class="lp6" style="{bx(J["lap"])}"><b>LedgerLeaf</b><span>Free trial, 14 days</span><em>43 sign-ups</em></div><div class="lp6 pp6" style="{bx(J["ph"])}"><b>Push</b><em>Sent</em></div>'
        if a == 'wholesale': x = f'<div class="clip6" style="{bx(J["note"])}"><b>Four clients</b><span>One wallet</span><hr><span>This week</span><b class="num">{R}6,420</b><span>Four CSV files</span></div>'
        L.append(f'<div class="tv6{" on" if k == 0 else ""}">{px("s_trades_" + a, ALT[a], lazy=k > 0)}{x}</div>')
    ctl = '<div class="ctl card"><div class="opt6 trd" role="group" aria-label="What you advertise">' + ''.join(f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}">{TAB[a]}</button>' for k, (a, b, *_) in enumerate(IND)) + '</div><div class="stk6">' + ''.join(f'<div class="tf6{" on" if k == 0 else ""}"><p>{e(TX[a])}</p><dl class="fe"><div><dt>Goal</dt><dd>{e(f[0][1])}</dd></div><div><dt>Formats</dt><dd>{e(f[1][1])}</dd></div><div><dt>Starts with</dt><dd><a href="{l}.html">{e(PR[l][0])}</a></dd></div></dl></div>' for k, (a, b, _, d, f, l) in enumerate(IND)) + '</div></div>'
    return scene('sg sg-trades', ''.join(L), words('Reach the people', 'who can buy it.', 'Set a budget, choose the cities and test the ad before it runs.', ctl, two(quiet('Compare all five', '#compare'))), '', 'trades', 'data-set6="trades" data-n="Advertisers"')

# ---- consoles: four tall panels
def work6():
    L, Ph = (.3601, .1581, .5126, .5714), (.846, .4478, .115, .4438); T = []
    for k, (s, nm, d, a, b, f) in enumerate(CASES):
        pic = px('s_desks_' + {'advertiser': 'adv', 'publisher': 'pub', 'admin': 'adm', 'ad-tester': 'tst'}[s], '', '', False).split('</i>')[-1] + f'<div class="lp" style="{pc(L)};background:#f7f4ec;--cb:{max(8, 100 - 159.5 / (size(f"media/{a}.webp")[0] / size(f"media/{a}.webp")[1])):.2f}%"><div class="brw"><i></i><i></i><i></i><span>{e(nm)}</span></div>{img(f"media/{a}.webp", nm + " console on a laptop")}</div><div class="phs" style="{pc(Ph)}">{img(f"media/{b}.webp", nm + " console on a phone")}</div>'
        T.append(f'<a class="pn6{" on" if k == 0 else ""}" href="#{s}" style="--k:{k}"><span class="pv6"><span class="pi6b">{pic}</span></span><span class="pt6"><b>{e(nm)}</b><em>{KIND[s]}</em><span class="pr6"><strong>{RESULT[s]}</strong><i>Look inside</i></span></span></a>')
    return scene('sg sg-work', '<i class="wl6" aria-hidden="true"></i>', words('Four consoles', 'for real campaigns.', 'Everything on this page is a screen you can open now, with sample records inside.', '<div class="ctl card"><ul class="wk6">' + ''.join(f'<li><button type="button" aria-pressed="{"true" if k == 0 else "false"}"><b>{e(nm)}</b><em>{RESULT[s]}</em></button></li>' for k, (s, nm, *_) in enumerate(CASES)) + '</ul></div>', two()), f'<div class="pns6">{"".join(T)}</div>', '', 'data-set6="panels" data-n="Consoles"')

# ---- publishers: five kinds of site, four columns
SITES = [('News site', 'multi-vendor', 'Many pages, new ones every hour. The feed slot does most of the work.', ('Many readers', 'Three slots', 'All day', 'By UPI')), ('Blog', 'd2c', 'One voice, loyal readers. One native slot after the second paragraph is plenty.', ('Loyal readers', 'One slot', 'After a new post', 'By UPI')), ('Community', 'multi-seller', 'Long visits and many pages. A header banner and a social bar suit it.', ('Members', 'Two slots', 'Evenings', 'Bank transfer')), ('City guide', 'dark-store', 'People looking for a place to go. Local campaigns fit well.', ('Visitors nearby', 'Two slots', 'Weekends', 'By UPI')), ('Several sites', 'multi-warehouse', 'Each site has its own slots and numbers. The balance is one.', ('All of them', 'Per site', 'Each its own', 'One payout'))]
def pub1():
    Q = ('Who reads', 'Slots', 'Busiest', 'Paid'); J = places('blocks_d2c')
    pic = ''.join(f'<div class="tv6{" on" if k == 0 else ""}">{px("s_blocks_" + b, "Wooden blocks on four columns, up to a column of coins", lazy=k > 0)}</div>' for k, (_, b, *_r) in enumerate(SITES)); al = lambda i: e('|'.join(s[3][i] for s in SITES))
    ov = ''.join(f'<p class="pl7" style="{bx(J[f"l{i}"])}"><span>{q}</span><b data-a="{al(i)}">{e(SITES[0][3][i])}</b></p>' for i, q in enumerate(Q))
    ctl = '<div class="ctl"><div class="zn6 md6" role="group" aria-label="Kind of website">' + ''.join(f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}" data-t="{e(m[2])}"><b>{e(m[0])}</b></button>' for k, m in enumerate(SITES)) + f'</div><p class="note6 card" aria-live="polite">{e(SITES[0][2])}</p><dl class="fe an6 card">' + ''.join(f'<div><dt>{q}</dt><dd data-a="{al(i)}">{e(SITES[0][3][i])}</dd></div>' for i, q in enumerate(Q)) + '</dl></div>'
    return lead_scene('blocks', 'models', pic, ov, words('Earn from the pages', 'people already read.', 'Add your site, paste one tag and watch the slots fill.', ctl, f'<div class="cta"><a class="btn" href="/signup">Add your website</a>{quiet("See the money move", "#models")}</div>'))

# ---- features: the switchboard
def feat1():
    J = places('switches')
    ov = ''.join(f'<button type="button" class="tk6" data-n="{e(m[0])}" data-l="{e(ONE[m[0]])}" aria-pressed="false" style="{bx(J[f"c{k}"])}"><i style="{cell("switches_on", J[f"c{k}"]).split(";", 4)[4]}"></i><b style="top:{(J[f"l{k}"][1] - J[f"c{k}"][1]) / J[f"c{k}"][3] * 100:.1f}%;height:{J[f"l{k}"][3] / J[f"c{k}"][3] * 100:.1f}%"><span>{e(SHORT[m[0]])}</span></b></button>' for k, m in enumerate(M))
    ctl = '<div class="ctl card"><h3>Start from a set</h3><div class="opt6 pre6" role="group" aria-label="Start from a set">' + ''.join(f'<button type="button" data-set="{e(s)}" aria-pressed="false">{n}</button>' for n, s in SETS) + f'</div><p class="why6" aria-live="polite"><b>Flip a switch</b><span>Each one says what it does.</span></p><div class="rw6"><p class="big6"><span>Switched on</span><b><i class="cnt6 num">0</i> of 26</b></p><div class="lst6"></div><a class="btn send6" href="{START}">Launch Campaign</a></div></div>'
    return lead_scene('tray', 'modules', px('s_switches', 'A board with twenty-six switches, one for each part', lazy=False), ov, words('Twenty-six parts,', 'ready when you are.', 'Use what a campaign needs today. The rest waits.', ctl, ''), '', 'switches_on')

# ---- how it connects: four binders that stay on your shelf
def conn1():
    J = places('binders')
    ov = ''.join(f'<button type="button" class="bd6" data-t="{e(b)}" aria-pressed="{"true" if k == 0 else "false"}" style="{cell("binders", J[f"c{k}"])};--k:{k}"><span style="left:{(J[f"l{k}"][0] - J[f"c{k}"][0]) / J[f"c{k}"][2] * 100:.2f}%;top:{(J[f"l{k}"][1] - J[f"c{k}"][1]) / J[f"c{k}"][3] * 100:.2f}%;width:{J[f"l{k}"][2] / J[f"c{k}"][2] * 100:.2f}%;height:{J[f"l{k}"][3] / J[f"c{k}"][3] * 100:.2f}%"><b>{e(a.replace("Your ", "").capitalize())}</b></span></button>' for k, (a, b) in enumerate(LAYERS))
    ctl = '<div class="ctl card"><h3>The day you add ads</h3>' + opts6('keep6', ('With RivinityADS', 'Rip and replace'), 0, 'On top or replaced') + f'<p class="why6" aria-live="polite"><b>{e(LAYERS[0][0])}</b><span>{e(LAYERS[0][1])}</span></p></div>'
    return lead_scene('binders', 'own', px('s_binders_empty', 'A shelf with four binders on it: website, creatives, tracking and money', lazy=False), ov, words('Keep what you have.', 'We run on top.', 'One tag for your pages and one link for your orders. Nothing is moved out.', ctl, two(quiet('Compared, side by side', '#compare'))), '', 'binders')

# ---- about: the studio wall
def about1():
    J = places('studio'); F = (('7', 'ad formats'), ('4', 'checks first'), ('3', 'consoles'), ('1', 'tag to add')); b = J['who']
    ov = f'<div class="fr6 idc" style="{bx(b)}">{LOGO}<p><b>Prakhar</b>Founder, RivinityADS</p><small>RIV-0001</small></div>' + ''.join(f'<p class="fg6" style="{bx(J[f"n{i}"])}"><b>{k}</b><span>{t}</span></p>' for i, (k, t) in enumerate(F)) + f'<div class="lp6 lg6" style="{bx(J["lap"])}">{LOGO}<b>RivinityADS</b></div>'
    return lead_scene('studio', 'about', px('s_studio', 'A studio wall with five picture frames above an oak desk', lazy=False), ov, words('An exchange you can see through.', 'Built by the person who answers.', 'Hello, I\u2019m Prakhar. One console to fund, test and launch campaigns, and honest slots that pay the sites that show them.', '', f'<div class="cta">{LAUNCH}<a class="btn q" href="contact.html">Write to Prakhar</a></div>'))

# ---- contact: your answers write the ticket on the clipboard
def contact1():
    J = places('agenda'); sel = lambda n, l, L: f'<label class="sl7"><span>{l}</span><select name="{n}">' + ''.join(f'<option>{x}</option>' for x in L) + '</select></label>'
    form = '<form class="ctl card ag6">' + sel('who', 'I am', ('An advertiser', 'A publisher')) + sel('what', 'About', ('Campaign setup', 'Billing question', 'Account access', 'Other')) + sel('soon', 'It is', ('Not urgent', 'Blocking me today')) + '<label class="sl7"><span>In short</span><input name="line" placeholder="My campaign is paused" maxlength="60" autocomplete="off"></label><p class="sum6"></p><button class="btn" type="submit">Open the ticket</button><output class="note6">Opens support with your words in it.</output></form>'
    ov = f'<div class="ppr6" style="{bx(J["paper"])}"><p class="th7"><span>Your ticket</span><b class="a0"></b></p><ol><li><b>It goes to</b><span class="a1"></span></li><li><b>We look at</b><span class="a2"></span></li><li><b>You can add</b><span class="a3"></span></li><li><b>You get</b><span class="a4"></span></li></ol><p class="fo7">Support, in your console</p></div>'
    return lead_scene('agenda', 'demo', px('s_agenda', 'A clipboard on a wall above an oak counter', lazy=False), ov, words('Ask a person.', 'The ticket writes itself.', 'A campaign, a placement or a payout. Four answers and we know where to look.', form, ''), 'ticket')

# ---- the live board
ASK7 = [('What is on air now?', 'Four slots, three of them filled. The video slot waits until its site is approved.', [['Slot', 'Format', 'State'], ['Dailynews', 'Native', 'Serving'], ['Techworld', 'Display', 'Serving'], ['Finstack', 'Video', 'Review']], 'Open the review queue', '/admin/campaigns'),
        ('Which city is ahead?', 'Delhi by views, Mumbai close behind. Both run at the same price.', [['City', 'Views', 'Taps'], ['Delhi', '31,400', '241'], ['Mumbai', '26,840', '191'], ['Pune', '0', '0']], 'Open the report', '/reports'),
        ('Which slot earns most?', 'The feed. Fewer views than the header, more taps and more rupees.', [['Slot', 'Views', 'Paid'], ['Feed', '6,820', R + '565'], ['Header', '9,100', R + '410'], ['Social bar', '2,500', R + '270']], 'Open the statistics', '/publisher/statistics'),
        ('What is waiting?', 'Three campaigns at the review desk. The oldest came in nine minutes ago.', [['Campaign', 'Checks', 'Wait'], ['Opening', '8 of 8', '9 min'], ['Serum', '4 of 4', '6 min'], ['Trial', '8 of 8', '2 min']], 'Open the queue', '/admin/campaigns'),
        ('Where is there room?', 'India has the most views to offer today, at a suggested eighteen rupees.', [['Country', 'A day', 'Rate'], ['India', '12,400', R + '18'], ['USA', '8,750', R + '24'], ['UK', '5,600', R + '21']], 'Open the traffic chart', '/traffic-chart')]
def board6():
    J = places('flap'); W = (10, 7, 7)
    row = lambda r: '<p>' + '<s></s>'.join(''.join(f'<i>{ch if ch != " " else "&nbsp;"}</i>' for ch in str(c).upper()[:w].ljust(w)) for c, w in zip(r, W)) + '</p>'
    ov = f'<div class="flp6" style="{bx(J["board"])}" aria-hidden="true">' + ''.join(row(r) for r in ASK7[0][2]) + '</div>'
    ctl = '<div class="ctl"><div class="zn6 fq6" role="group" aria-label="Questions">' + ''.join(f'<button type="button" aria-pressed="{"true" if k == 0 else "false"}"><b>{q[0]}</b></button>' for k, q in enumerate(ASK7)) + f'</div><div class="card an7"><p class="note6" aria-live="polite">{ASK7[0][1]}</p><a class="btn act6" href="{ASK7[0][4]}">{ASK7[0][3]}</a></div></div>' + data6(ASK7)
    return lead_scene('flap', 'agents', px('s_flap', 'A departure board on a wall, showing the answer in three columns', lazy=False), ov, words('Every slot,', 'as it serves.', 'Slots, campaigns and cities on one board. Sample data on this page, your own in the console.', ctl, ''))
def trays1():
    J = places('trays'); T = [('Serving', 'The slot has an ad.', ('A reader sees it', 'Both sides count it', 'The wallet pays for it')), ('Review', 'A person is reading.', ('The ad or the site', 'Oldest first', 'Target: 15 minutes')), ('Empty', 'Nothing fits yet.', ('No ad of that size', 'No ad for that city', 'It asks again next time'))]
    ov = ''.join(f'<div class="sh6" style="{bx(J[f"p{i}"])}"><b>{b}</b><ul>' + ''.join(f'<li>{x}</li>' for x in L) + f'</ul></div><p class="tl6" style="{bx(J[f"l{i}"])}"><b>{a}</b></p>' for i, (a, b, L) in enumerate(T))
    small = '<div class="trio card tr6m">' + ''.join(f'<p><b>{a}</b><span>{", ".join(x[0].lower() + x[1:] if k else x for k, x in enumerate(L))}.</span></p>' for a, b, L in T) + '</div>'
    return scene('cu cu-b sg-agents tr7', px('s_trays', 'Three paper trays on a counter') + f'<div class="ov">{ov}</div>', '<div class="say" data-w><h2>Three words, one meaning each.</h2><p class="lead">What the last column on the board is telling you.</p>' + small + '</div>', '', 'states', 'data-n="What it says"')

# ---- ad formats: pick one and see it land on a page, on a desk screen and on a phone
FM = [('banner', 'Banner', 'a_banner', 'A strip above or inside the content.', 'Being remembered', 'Top of the page', '728 x 90'), ('native', 'Native', 'a_native', 'Styled to sit among the stories.', 'Being read', 'In the feed', '1.91:1'), ('display', 'Display', 'a_display', 'A clear box beside the text.', 'A direct offer', 'Beside the story', '300 x 250'), ('video', 'Video', 'a_video', 'Fifteen seconds inside the page.', 'Showing how it moves', 'Between paragraphs', '16:9'), ('push', 'Push', 'a_push', 'A short message from the browser.', 'News for today', 'A notification', 'Text'), ('social', 'Social bar', 'a_social', 'A small card that floats on the page.', 'Launches and events', 'Bottom corner', 'Floating'), ('pop', 'Popunder', 'a_pop', 'A page that waits behind the window.', 'Landing page visits', 'Behind the window', 'A page')]
def page_mock(w):
    A = lambda k, c='': f'<figure class="fm fm-{k} {c}"><img src="media/{dict((f[0], f[2]) for f in FM)[k]}.webp" alt=""></figure>'
    ln = lambda *W: ''.join(f'<i style="width:{x}%"></i>' for x in W)
    return f'<div class="pgm pgm-{w}"><div class="pgh"><b>The Daily News</b><span>City</span><span>Food</span><span>Work</span></div>{A("banner")}<div class="pgb"><div class="pgt"><h4>The last tram line gets a second life</h4><u style="background-image:url(media/st_city.webp)"></u><p>{ln(100, 96, 88)}</p>{A("video")}{A("native")}<p>{ln(100, 92, 97, 60)}</p></div><aside>{A("display")}<b>Most read</b><p>{ln(92, 80)}</p><p>{ln(88, 70)}</p><p>{ln(95, 62)}</p></aside></div>{A("push")}{A("social")}<div class="fm fm-pop"><div><b>Weekend offer</b><span>Your landing page, waiting behind</span></div></div></div>'
def formats1():
    J = places('formats'); ov = f'<div class="fms" style="{bx(J["screen"])}">{page_mock("d")}</div><div class="fms fmp" style="{bx(J["phone"])}">{page_mock("m")}</div>'
    ctl = '<div class="ctl card"><div class="opt6 fmo" role="group" aria-label="Ad format">' + ''.join(f'<button type="button" data-f="{f[0]}" data-d="{e("|".join(f[3:]))}" aria-pressed="{"true" if k == 1 else "false"}">{f[1]}</button>' for k, f in enumerate(FM)) + f'</div><p class="note6" aria-live="polite">{FM[1][3]}</p><dl class="fe"><div><dt>Best for</dt><dd class="f1">{FM[1][4]}</dd></div><div><dt>Where</dt><dd class="f2">{FM[1][5]}</dd></div><div><dt>Size</dt><dd class="f3">{FM[1][6]}</dd></div></dl></div>'
    return lead_scene('formats', 'formats', px('s_formats', 'A page on a desk screen and on a phone, with an ad in it', lazy=False), ov, words('Every format,', 'shown where it serves.', 'Pick one and see it land on a page, on a desk and on a phone.', ctl, f'<div class="cta"><a class="btn" href="/ad-tester">Test your own</a>{quiet("Compare them all", "#compare")}</div>'))
