# python3 pages.py builds everything. This file: the shared pieces and the homepage, thirteen scenes, each one screen.
# Words: brand.py and details.py. Look: src/*.css. Behaviour: src/*.js. Pictures: studio/ (Blender) and creatives/ (sample ads and console screens). Output: ../public
import os, re, html, json, glob, time, math
from PIL import Image
from brand import *
ROOT = os.path.dirname(os.path.abspath(__file__)); D = os.path.normpath(ROOT + '/../public'); S = ROOT + '/src'; DATA = ROOT + '/data/'; e = html.escape; rd = lambda p: open(p, encoding='utf-8').read()
import hashlib
V = hashlib.md5(b''.join(open(f, 'rb').read() for f in sorted(glob.glob(S + '/*')))).hexdigest()[:8]
SZ = {}
def size(p):
    if p not in SZ: SZ[p] = Image.open(f'{D}/{p}').size
    return SZ[p]
def img(p, alt='', cls='', lazy=True, attr=''):
    w, h = size(p); return f'<img src="{p}" width="{w}" height="{h}" alt="{e(alt)}"' + (f' class="{cls}"' if cls else '') + (' loading="lazy" decoding="async"' if lazy else '') + (' ' + attr if attr else '') + '>'
ARR = '<svg viewBox="0 0 18 14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1 7h15M10.5 1.5 16 7l-5.500 5.500"/></svg>'
go = lambda t, u: f'<a class="go" href="{u}">{t}{ARR}</a>'
pc = lambda r: f'left:{r[0] * 100:.2f}%;top:{r[1] * 100:.2f}%;width:{r[2] * 100:.2f}%;height:{r[3] * 100:.2f}%'
def table(rows): return '<div class="tb"><table><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in rows[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</tbody></table></div>'
opts = lambda n, l, L: f'<select name="{n}" aria-label="{l}">' + ''.join(f'<option>{x}</option>' for x in L) + '</select>'
GRP = {g: [s for s, p in PR.items() if p[1] == g] for g in GN}; M = PARTS; ORDER12 = list(PR); START = '/overview'
NAV = [('advertisers.html', 'Advertisers'), ('publishers.html', 'Publishers'), ('ad-formats.html', 'Ad formats'), ('consoles.html', 'Consoles'), ('contact.html', 'Contact')]
LAUNCH = f'<a class="btn" href="{START}">Launch Campaign</a>'
FAV = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'><rect width='40' height='40' rx='10' fill='%231f3d33'/><path d='M10 30V17.5C10 12 14.200 8 19.500 8S29 12 29 17.500V30M15.500 30V18a4 4 0 0 1 8 0v12M20 24l6 6' fill='none' stroke='%23fffdf8' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/></svg>"
ALT = {'plan': 'Three ads are pinned to a board, each with a green tick', 'visit': 'A map pin, a small billboard, a shopping bag and coins on a counter', 'same': 'A page on a stand, with one ad slot stepping into it', 'road': 'A megaphone, a clipboard, a stamp, a billboard and a cursor in a row'}
css = rd(S + '/site.css').replace('bricolage-grotesque-latin-wght-normal', 'bricolage-grotesque-latin-opsz')
def assets():
    """the style sheets and scripts, as they are; the home sheet starts with the part of site.css that comes before the old hero"""
    w = lambda f, t: open(D + '/' + f, 'w', encoding='utf-8').write(t)
    w('home.css', css[:css.index('/* hero */')] + rd(S + '/scenes.css') + rd(S + '/riv.css')); w('home.js', rd(S + '/scenes.js'))
    for f in ('sub.css', 'sub.js', 'more.css', 'more.js', 'own.css', 'own.js', 'nine.css', 'nine.js', 'riv.js'): w(f, rd(S + '/' + f))
CAPS = {f[4:-5] for f in os.listdir(D + '/art') if f.startswith('cap_')}
def px(n, alt='', cls='', lazy=True, attr='', sizes='(max-width:900px) 160vw, max(100vw, 178vh)'):
    w, h = size(f'art/x_{n}.webp'); cap = f'<i class="cap{" " + cls if cls else ""}" style="background-image:url(art/cap_{n}.webp)" aria-hidden="true"{" " + attr if attr else ""}></i>' if n in CAPS else ''; return cap + f'<img src="art/x_{n}_m.webp" srcset="art/x_{n}_s.webp 900w, art/x_{n}_m.webp 1600w, art/x_{n}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"' + (f' class="{cls}"' if cls else '') + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + (' ' + attr if attr else '') + '>'
def scene(cls, pic, say='', rest='', i='', attr=''): return f'<section class="sc {cls}"{f" id={i}" if i else ""}{" " + attr if attr else ""}><div class="vp"><div class="pic">{pic}</div></div>{say}{rest}</section>'
def hd(k, t='h2'): a, b, c = HX[k]; return f'<{t}>{a}' + (f' <span>{b}</span>' if b else '') + f'</{t}>' + (f'<p class="lead">{c}</p>' if c else '')
say = lambda k, more='', cls='', t='h2': f'<div class="say{" " + cls if cls else ""}" data-w>{hd(k, t)}{more}</div>'
sheet = lambda k, more, t='h2': f'<div class="sheet"><div class="in" data-w>{hd(k, t)}{more}</div></div>'                       # on a busy picture the words stand on paper that comes from the left edge
P_ = lambda n: img(f'media/{n}.webp')
def two(a): w = size(f'media/{a}.webp')[0]; return f'srcset="media/{a}_s.webp 800w, media/{a}.webp {w}w" sizes="(max-width:900px) 82vw, 56vw"'
CHEV = '<svg class="chv" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m1 1.5 5 5 5-5"/></svg>'
SHUT = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><path d="m3 3 10 10M13 3 3 13"/></svg>'

# ---- 1. what it is. The line you type becomes a small set of ads; each part of the story plays its own film
TRY = [('a grocery box', 'A weekly box for Daily Crate'), ('an invoicing app', 'A free trial for LedgerLeaf'), ('a shoe launch', 'A shoe launch for Stridewell')]
def hero1():
    J = json.loads(rd(DATA + 'places/hero_board.json'))['board']; n = 18
    slat = ''.join(f'<i style="--i:{k}"><b></b><b></b><b></b></i>' for k in range(n))
    pics = px('s_hero_board', 'A lit billboard on a studio wall above a megaphone, a clipboard, a stamp and coins', 'on', False, 'data-act="desk"') + f'<div class="tri3 on" role="img" aria-label="A sample ad on the billboard" style="{pc(J)};--n:{n}">{slat}</div>'
    goods = ''.join(f'<li><span class="ph">{img(f"media/{f}.webp", "", lazy=False)}</span><b>{n}</b><span class="num">{p}</span></li>' for f, n, p in (('a_native', 'Native', '1.91:1'), ('a_serum', 'Story', '9:16'), ('a_landing', 'Landing page', 'Loads')))
    b_ = [f'<button type="button" class="tryb" data-v="{v}">{n}</button>' for n, v in TRY]
    make = ('<div class="maker"><form class="brief"><label for="brief">Describe your campaign</label><input id="brief" name="b" placeholder="A serum launch for Nila Botanics" maxlength="60" autocomplete="off"><button class="btn" type="submit">Build it</button></form>'
            f'<p class="tryl">Or try {b_[0]}, {b_[1]} or {b_[2]}</p>'
            f'<div class="shopm" data-s="live" aria-live="off"><div class="sb"><b>Nila Botanics</b><span class="url">3 formats</span><i><span>Draft</span><span>Ready</span></i></div><ul>{goods}</ul></div></div>')
    return scene('h1sc', pics, say('hero', make, t='h1'))

# ---- 2. what you get: all twelve by name, over the street they stand on
B = json.loads(rd(DATA + 'bases.json')); VH = json.loads(rd(DATA + 'vehicles.json'))
for b in (1, 2): B[f'street{b}']['shops'] = [[ORDER12[(b - 1) * 6 + k], *q[1:], q[0]] for k, q in enumerate(B[f'street{b}']['shops'])]      # our tools, in the order of the shops
DARK = {q[0] for b in (1, 2) for q in B[f'street{b}']['shops'] if q[-1] in ('marketplaces', 'self-checkout')}
def veh(n):
    W_, H_ = VH[n]['size']; wh = VH[n]['wheels']; sh = ''.join(f'<i class="cs" style="left:{(x - s * .62) * 100:.1f}%;width:{s * 124:.1f}%"></i>' for x, y, s in wh)
    return f'<div class="car1" data-v="{n}" style="aspect-ratio:{W_}/{H_}"><i class="sh"></i>{sh}<div class="bd"><img src="art/r_{n}.webp" alt="" loading="lazy">' + ''.join(f'<i class="wh" style="left:{(x - s / 2) * 100:.2f}%;top:calc({y * 100:.2f}% - {s * W_ / H_ * 50:.2f}%);width:{s * 100:.2f}%;background-image:url(art/r_{n}_{"b" if n in ("scooter", "auto") else "w"}{k}.webp)"></i>' for k, (x, y, s) in enumerate(wh)) + '</div></div>'
def store1(k='products', t='h2'):
    def shop(b, n, s, x, y, w, h): return f'<a class="shp" href="{s}.html" tabindex="-1" aria-hidden="true" data-s="{s}" style="{pc((x, y, w, h))};--k:{(b * 6 + n) % 4}"><b class="{"dk" if s in DARK else ""}">{e(STREET.get(s, PR[s][0]))}</b><i class="shut"></i></a>'
    pic = ''.join(f'<div class="blk">{px(f"side{b + 1}", "Six shops on a quiet street" if b == 0 else "", sizes="(max-width:900px) 160vw, 104vw")}' + ''.join(shop(b, n, *q[:5]) for n, q in enumerate(B[f'street{b + 1}']['shops'])) + '</div>' for b in (0, 1)) + '<div class="lane far1" aria-hidden="true" data-one>' + veh('scooter') + veh('car') + '</div><div class="lane near1" aria-hidden="true" data-one>' + veh('van') + veh('auto') + '</div>'
    grp = '<div class="grps">' + ''.join(f'<section class="gr{" on" if n == 0 else ""}" data-g="{n}"><h3><button type="button" aria-expanded="{"true" if n == 0 else "false"}"><b>{GN[g]}</b><span class="nm4">{", ".join(e(PR[s][0]) for s in L)}</span>{CHEV}</button></h3><div class="gb"><ul>' + ''.join(f'<li><a href="{s}.html" data-s="{s}"><img src="art/o_{s}_s.webp" alt="" width="52" height="44" loading="lazy"><span><b>{e(PR[s][0])}</b>{e(LINE.get(s, PR[s][2]))}</span>{ARR}</a></li>' for s in L) + '</ul></div></section>' for n, (g, L) in enumerate(GRP.items())) + '</div>'
    return scene('strt str2', pic, sheet(k, grp, t), '', 'products', 'data-at="0"')
def street1(k='products', t='h2', three=None, i='products'):
    fy = lambda y: (y * 945 - 94) / 851
    def shop(b, k, s, x, y, w, h): return f'<a class="shp" href="{s}.html" tabindex="-1" aria-hidden="true" data-s="{s}" style="{pc(((b + x) / 2, fy(y), w / 2, h * 945 / 851))};--k:{b * 6 + k}"><b class="{"dk" if s in DARK else ""}">{SIGN[s]}</b><i class="shut"></i></a>'
    pic = px('row', 'A street of twelve shops, one for each tool', sizes='(max-width:900px) 300vw, 100vw') + ''.join(shop(b, k, *q[:5]) for b in (0, 1) for k, q in enumerate(B[f'street{b + 1}']['shops'])) + '<div class="lane far1" aria-hidden="true">' + veh('scooter') + veh('car') + '</div><div class="lane near1" aria-hidden="true">' + veh('van') + '</div>'
    three = three or '<div class="grp3" data-w>' + ''.join(f'<div class="card"><h3>{GN[g]}</h3><ul>' + ''.join(f'<li><a href="{s}.html" data-s="{s}"><b>{e(PR[s][0])}</b><span>{e(LINE.get(s, PR[s][2]))}</span></a></li>' for s in L) + '</ul></div>' for g, L in GRP.items()) + '</div>'
    return scene('strt', pic, say(k, t=t), three, i)

# ---- 3. what your team uses: one screen, the twelve tools in its own sidebar
SPOT = (.4126, .1528, .5193, .5774)
def wid(s):
    T = lambda n, a, b='': f'<div class="tl">{P_(n)}<b>{a}</b>{b}</div>'; sp = lambda x: f'<span>{x}</span>'
    return {
     'campaign-posting': lambda: '<div class="wgt w1"><div class="wb"><b>Store opening</b><span>Corner Roast, Delhi and Mumbai</span></div>' + T('a_cafe', 'Native', sp('Ready')) + T('a_social', 'Social bar', sp('Ready')) + T('a_push', 'Push', '<span class="fl"><i>Checking</i><i>Ready</i></span>') + T('a_story', 'Story', sp('Draft')) + '</div>',
     'targeting': lambda: '<div class="wgt w7"><div class="sz">' + P_('a_cafe') + '<div><b>Around Khar, Mumbai</b><p><i>10</i><i class="yes">25</i><i>50</i><i>km</i></p><span>Food, events and travel, evenings</span></div></div><ul class="brn"><li class="on"><b>Mumbai</b>26,840 impressions</li><li><b>Delhi</b>31,400 impressions</li><li><b>Pune</b>Paused, 10 km</li></ul></div>',
     'preflight': lambda: '<div class="wgt w8"><div class="bagr">' + ''.join(f'<span style="--k:{k}">{P_(n)}</span>' for k, n in enumerate(('a_native', 'a_display', 'a_video', 'a_push', 'a_social', 'a_pop'))) + '<i class="bm"></i></div><p><b class="num">4 of 4 checks passed</b><span>Size, format, policy and landing page.</span></p></div>',
     'campaign-reports': lambda: '<div class="wgt w4 calc1" data-calc="cpm"><label><span>Impressions</span><b class="num v"></b></label><input type="range" min="1" max="100" value="58" aria-label="Impressions, in thousands"><div class="tr3"><span>Spend<b class="p1"></b></span><span>Clicks, at 0.74%<b class="p2"></b></span><span>Orders, at 4.17%<b class="p3"></b></span></div><p>Worked out <span class="x">from the rates of this campaign.</span></p></div>',
     'websites': lambda: '<div class="wgt w10"><div class="grd">' + ''.join(f'<i class="{"p" if k in (0, 3, 5, 6, 10, 12, 14, 15, 19) else ""}">{("News", "City", "Life")[k // 7]} {1 + k % 7}</i>' for k in range(21)) + '<svg viewBox="0 0 700 300" preserveAspectRatio="none" aria-hidden="true"><path pathLength="100" d="M12 100H690V200H12"/></svg></div><p><b>Nine pages carry the tag</b> <span>dailynews.com, twenty-one pages.</span></p></div>',
     'placements': lambda: '<div class="wgt w6"><div class="pf"><b class="av">DN</b><span><b>dailynews.com</b>Approved, three slots serving</span><i>News</i></div><div class="sg3"><span>In its slots now</span>' + T('a_banner', 'Header', sp('728 x 90')) + T('a_native', 'In the feed', sp('1.91:1')) + T('a_social', 'Social bar', sp('Floating')) + '</div></div>',
     'statistics': lambda: '<div class="wgt w3"><div class="rg"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="43"/><circle class="go1" cx="50" cy="50" r="43" pathLength="100"/></svg><b class="num"><span>1.16%</span><small>click rate</small></b></div><ul class="stg"><li class="d">Feed, native: 1.77%</li><li class="d">Social bar: 1.40%</li><li class="n">Header, banner: 0.64%</li><li>Side column: not serving yet</li></ul></div>',
     'earnings': lambda: f'<div class="wgt w2"><div class="bx"><span>This month</span><b class="num">{R}1,245.50</b><small>From 18,420 impressions</small></div><i class="ln"></i><div class="sl"><div>{P_("a_native")}<span><b>In the feed</b>{R}565.30</span></div><div>{P_("a_banner")}<span><b>Header</b>{R}410.20</span></div><div class="you"><span><b>Social bar</b>{R}270.00</span></div></div></div>',
     'campaign-review': lambda: '<div class="wgt w3"><div class="rg"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="43"/><circle class="go1" cx="50" cy="50" r="43" pathLength="100"/></svg><b class="num"><span class="cdn">5:40</span><small>to the target</small></b></div><ul class="stg"><li class="d">Four checks passed</li><li class="d">Landing page opened</li><li class="n">Reading the creative</li><li>Answer: approve or send back</li></ul></div>',
     'live-delivery': lambda: '<div class="wgt w9"><div class="ofrom"><span>Slot on dailynews.com</span><b>Native, Mumbai, phone</b></div><i class="ln"></i><ul><li class="on"><b>Store opening</b><span>Mumbai, 1.91:1, on pace</span><i style="--w:92%"></i></li><li><b>Free trial</b><span>Delhi only</span><i style="--w:12%"></i></li><li><b>Shoe launch</b><span>Video, other size</span><i style="--w:34%"></i></li></ul></div>',
     'wallet': lambda: f'<div class="wgt w4 calc1" data-calc="fund"><label><span>Add to the wallet</span><b class="num v"></b></label><input type="range" min="1" max="100" value="100" aria-label="Amount, in steps of 500"><div class="tr3"><span>UPI<b>Instant</b></span><span>Card<b>Instant</b></span><span>Bank transfer<b>Manual</b></span></div><p>Pays for about <b class="num o"></b> <span class="x">impressions</span></p></div>',
     'conversions': lambda: f'<div class="wgt w5"><div class="lk"><span>Click c-8841, 11:12</span><b>Native, Mumbai</b><i>dailynews.com</i></div><i class="sw" aria-hidden="true"></i><div class="lk"><span>Came back at 11:19</span><b>Order placed</b><i>{R}1,240</i></div><p>This one cost <b class="num">{R}72.00</b><em>Counted once</em></p></div>'}[s]()
def mn(s):
    name, title, nav, kp, hd_, rows = SCR[s]
    return (f'<div class="tp"><b>{e(title)}</b><span>Sample records</span></div><div class="k4">' + ''.join(f'<div><span>{a}</span><b class="num">{b}</b><i>{c or "&nbsp;"}</i></div>' for a, b, c in kp)
            + f'</div><div class="mid">{wid(s)}</div><div class="t1"><table><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in hd_) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows[:3]) + '</tbody></table></div>')
def words(s): a, b, c = PX[s]; return f'<h3>{e(PR[s][0])}</h3><p>{e(PR[s][2])}</p><dl><div><dt>For</dt><dd>{e(a)}</dd></div><div><dt>Ends</dt><dd>{e(b)}</dd></div><div><dt>Example</dt><dd>{e(c)}</dd></div></dl>{go("About this tool", s + ".html")}'
def inside(k='admin', t='h2'):
    side = '<div class="nav1" role="tablist" aria-label="Tools" aria-orientation="vertical">' + ''.join(f'<div class="ng" role="presentation"><span>{GN[g]}</span>' + ''.join(f'<button type="button" role="tab" data-s="{s}" aria-selected="{"true" if s == ORDER12[0] else "false"}" aria-controls="inw">{e(PR[s][0])}<i aria-hidden="true"></i></button>' for s in L) + '</div>' for g, L in GRP.items()) + '</div>'
    pic = px('s_desks_all', 'A large screen on a desk, running the RivinityADS console') + f'<div class="scr" style="{pc(SPOT)}"><div class="ui">{side}<div class="mn">{mn(ORDER12[0])}</div></div></div>'
    step = f'<div class="stepr"><button type="button" class="rb" data-d="-1" aria-label="Previous tool">{ARR}</button><span><b class="now">1</b> of 12</span><button type="button" class="rb" data-d="1" aria-label="Next tool">{ARR}</button></div>'
    return scene('ins', pic, say(k, t=t, more=f'<div class="sel" id="inw" role="tabpanel">{words(ORDER12[0])}</div>{step}'), ''.join(f'<template data-s="{s}"><div class="a">{words(s)}</div><div class="b">{mn(s)}</div></template>' for s in PR), 'inside')

# ---- 4. one campaign: four steps by hand, then a reader sees it, taps it and rides to the new shop
T1 = json.loads(rd(DATA + 'town.json')); G1 = T1['ground']
def pin1(k, t, p): return f'<div class="pin1" data-pin="{k}" style="left:{p[0] * 100:.2f}%;top:{p[1] * 100:.2f}%"><b>{t}</b></div>'
STEP = [('10:02', 'Campaign posted', f'Two cities, 25 km around each, {R}50,000'), ('10:09', 'Pre-flight passed', 'Size, format, policy and landing page'), ('10:21', 'Approved', 'A person read it first'), ('10:52', 'Seen and tapped', 'In the feed, on a phone in Bandra'), ('11:19', 'At the new shop', 'Visit counted, cost and all')]
def town1(k='order', t='h2'):
    pic = '<div class="cam1" data-ground=\'' + json.dumps(G1) + '\'>' + px('town', 'A detailed miniature city with shops, homes, parks and streets') + '<svg viewBox="0 0 2688 1512" aria-hidden="true"><path class="rt"/><path class="rd1"/></svg><img class="front" src="art/x_town_front_m.webp" srcset="art/x_town_front_m.webp 1600w, art/x_town_front.webp 2688w" sizes="(max-width:900px) 160vw, max(100vw, 178vh)" alt="" loading="lazy" decoding="async" width="2688" height="1512">' + pin1('shop', 'New shop, Khar', (.404, .338)) + pin1('home', 'Reader, Bandra', (.948, .47)) + '</div><i class="crs" aria-hidden="true"></i>'
    st5 = '<ol class="steps1">' + ''.join(f'<li{" class=on" if k == 0 else ""}><button type="button"><time>{a}</time><b>{b}</b><span>{d}</span></button></li>' for k, (a, b, d) in enumerate(STEP)) + f'</ol><div class="ord1">{img("media/a_cafe.webp")}<p><b>Store opening</b>Corner Roast. Sample campaign.</p><span class="num">{R}50,000</span></div>'
    return scene('twn', pic, sheet(k, st5, t), '', 'order')

# ---- 5. one launch: choose the formats, fund them, watch the same count change in three consoles
GOODS = [('a_native', 'Native', 1500, '1.91:1'), ('a_display', 'Display', 900, '300 x 250'), ('a_video', 'Video', 2400, '16:9'), ('a_push', 'Push', 600, 'Text'), ('a_pop', 'Popunder', 750, 'Page'), ('a_social', 'Social bar', 1100, 'Floating')]
def till1(k='stock', t='h2'):
    P1 = {'till': (.1391, .293, .381, .4339), 'reader': (.5625, .6508, .0521, .0754)}
    pic = px('s_launch', 'A shop counter with a screen, a card reader and a receipt printer')
    pic += f'<div class="till1" style="{pc(P1["till"])}"><div class="tbar"><b>New campaign</b><span class="cust"><i>CR</i>Corner Roast, two cities</span></div><div class="gds">' + ''.join(f'<button type="button" data-n="{n}" data-p="{p}" aria-label="Add {n}, {R}{p:,}"><span class="ph">{img(f"media/{f}.webp")}</span><b>{n}</b><span class="num">{R}{p:,}</span><small>{z}</small></button>' for f, n, p, z in GOODS) + '</div><div class="bil"><h3>Plan 1042</h3><ul></ul><p class="emp">Tap a format to add it.</p><div class="mth" role="group" aria-label="Payment">' + ''.join(f'<button type="button" aria-pressed="{"true" if x == "UPI" else "false"}">{x}</button>' for x in ('UPI', 'Card', 'Bank')) + '</div><div class="sum num"><span>One day</span><span class="tot">' + R + '0</span></div><button class="pay" type="button" disabled>Fund the day</button></div></div>'
    pic += '<ul class="card pts1"><li><b>Any way to pay</b>UPI, card or net banking</li><li><b>One wallet</b>Every campaign draws from it</li><li><b>Checked first</b>Nothing runs before review</li></ul>'
    pic += f'<div class="rdr" style="{pc(P1["reader"])}" role="status"><b>Ready</b></div><div class="ppr" style="left:68.35%;width:17.1%;height:65%"><div class="slip1" title="Pull up to tear"><h3>Corner Roast</h3><p class="c">Store opening</p><p class="c">12 Dec, 10:02</p><hr><div class="lines"></div><hr><p class="t num"><span>Total</span><span class="tot2"></span></p><p><span>Paid</span><span class="how">UPI</span></p><p><span>Impressions, about</span><span class="pts num"></span></p><hr><p class="c">Runs after review</p><div class="brc" aria-hidden="true"></div></div></div>'
    cnt = '<div class="cnt1" aria-label="Ads live now">' + ''.join(f'<div class="tick"><span>{n}</span><em aria-hidden="true"></em><div class="fp num" data-n="42"><i>4</i><i>2</i></div></div>' for n in ('Advertiser', 'Publisher', 'Admin')) + '</div>'
    return scene('tl1', pic, say(k, cnt, t=t), '', 'counter')

# ---- 6. the report: three questions with their answers; the printer prints the one you ask for
PRN = json.loads(rd(DATA + 'printer.json'))
def rail1(k='agent', t='h2'):
    slot = PRN['slot']; w, h = PRN['size']
    face = lambda a: f'<h3>{e(a["q"])}</h3><p>{e(a["say"])}</p><hr>' + table(a['rows']) + '<hr><p class="ok1"><span>From your own report</span><b>Checked</b></p>'
    prn = f'<div class="prn" style="--ar:{w}/{h};--sl:{slot[0][0] * 100:.2f}%;--sw:{(slot[1][0] - slot[0][0]) * 100:.2f}%;--sy:{(slot[0][1] + .008) * 100:.2f}%"><div class="mach"><img src="art/printer.webp" srcset="art/printer_s.webp 760w, art/printer.webp {w}w" sizes="(max-width:900px) 92vw, 36vw" width="{w}" height="{h}" alt="A label printer hanging from a steel rail" loading="lazy" decoding="async"><i class="led" style="left:{PRN["lamp"][0] * 100:.2f}%;top:{PRN["lamp"][1] * 100:.2f}%"></i></div><div class="pout" title="Pull down to tear"><article class="slp">{face(ASK[0])}</article></div></div>'
    asks = '<div class="asks" role="tablist" aria-label="Questions">' + ''.join(f'<button type="button" role="tab" aria-selected="{"true" if n == 0 else "false"}" data-k="{n}"><span>{e(a["q"])}</span><em>{"Printed" if n == 0 else "Print"}</em></button>' for n, a in enumerate(ASK)) + '</div>' + f'<p class="next2"><span><b>Your call</b>Nothing changes until you say so.</span><button class="btn act" type="button" data-done="{e(ASK[0]["done"])}">{e(ASK[0]["act"])}</button></p>'
    return scene('ral', px('rack3', 'A steel rail on a tiled wall above a wooden counter') + prn, say(k, asks, t=t), ''.join(f'<template data-k="{n}" data-act="{e(a["act"])}" data-done="{e(a["done"])}">{face(a)}</template>' for n, a in enumerate(ASK)), 'agent')

# ---- 7. five ways in: all five in words, the chosen one on the meadow. Ads and money travel the same road, from the advertiser to the page
PC = {'warehouse': ('b_warehouse', 'The exchange'), 'shop': ('b_shop', 'Your shop'), 'sellers': ('b_sellers', 'Your clients'), 'trade': ('b_trade', 'Your brand'), 'darkstore': ('b_darkstore', 'Your app team'), 'home': ('b_home', 'A website'), 'home2': ('b_home', 'Another website')}
def _way(a, *homes):
    n = len(homes); d = {a: (255, 225), 'warehouse': (650, 500) if n > 1 else (640, 560)}; m = {a: (280, 190), 'warehouse': (700, 500)}
    for h, p, q in zip(homes, ((1005, 245), (1060, 590)) if n > 1 else ((1005, 245),), ((270, 830), (720, 900))): d[h] = p; m[h] = q
    return d, m, [(a, 'warehouse')] + [('warehouse', h) for h in homes]
MD = {'d2c': _way('shop', 'home'), 'multi-vendor': _way('trade', 'home', 'home2'), 'dark-store': _way('darkstore', 'home'), 'local-marketplace': _way('sellers', 'home', 'home2'), 'multi-warehouse': _way('shop', 'home', 'home2')}; MD = {k: (*v, WAYS[k]) for k, v in MD.items()}
def lawn1(k='models', t='h2'):
    PJ = json.loads(rd(DATA + 'pieces.json')); K = {'home2': 'home'}; pcs = {}
    for i in PC: q = PJ[K.get(i, i)]; b, (w, h) = q['box'], q['size']; pcs[i] = [round(b[0] + b[2] / 2, 4), round(((b[1] + b[3]) * h - b[2] * w * .545 / 2) / w, 4), round(h / w, 4)]
    js = {k: {'d': v[0], 'm': v[1], 'e': v[2], 'f': v[3]} for k, v in MD.items()}
    pic = px('lawn', '') + '<div class="fld"><svg aria-hidden="true"></svg>' + ''.join(f'<div class="pce off" data-id="{i}" style="--ax:{pcs[i][0]};--ay:{pcs[i][1]}">{img(f"art/x_p_{K.get(i, i)}.webp")}<span>{n}</span></div>' for i, (a, n) in PC.items()) + '</div>'
    five = '<div class="five">' + ''.join(f'<button type="button" data-k="{m[0]}" aria-pressed="{"true" if k == 0 else "false"}"><b>{e(m[1])}</b><span>{e(MX[m[0]])}</span><dl>' + ''.join(f'<div><dt>{x}</dt><dd>{v}</dd></div>' for x, v in zip(WAY, MD[m[0]][3])) + '</dl></button>' for k, m in enumerate(MOD)) + '</div>'
    return scene('lwn', pic, sheet(k, five, t), '<div class="posts" data-w>' + ''.join(f'<div><span>{n}</span><b>{v}</b></div>' for n, v in zip(WAY, MD['d2c'][3])) + '</div><script type="application/json" id="mdata">' + json.dumps({'m': js, 'p': pcs}) + '</script>', 'models')

# ---- 8. twenty-six parts: four groups in words, every drawer named, each opens a card with a small working example
ONE = {m[0]: m[2] for m in M}; SHORT = {m[0]: m[1] for m in M}; MODS = {m[0]: (m[3], m[4], m[5]) for m in M}
def small(x):
    k = x[0]; hd_ = lambda t: f'<h4>{e(t)}</h4>'; act = lambda a, d: f'<button type="button" class="btn mb" data-done="{e(d)}">{e(a)}</button>'
    if k == 'bars': return hd_(x[1]) + '<div class="ebar">' + ''.join(f'<p style="--w:{v}%;--k:{i}"><span>{e(a)}</span><i></i><b class="num">{e(t)}</b></p>' for i, (a, v, t) in enumerate(x[2])) + '</div>'
    if k == 'ad': return f'<figure class="ead">{P_(x[1])}<figcaption>{e(x[2])}</figcaption></figure>'
    if k == 'find': return f'<div class="efind"><p class="qq">{e(x[1])}</p><div>' + ''.join(f'<span style="--k:{i}">{P_(f)}<b>{e(t)}</b></span>' for i, (f, t) in enumerate(x[2])) + '</div></div>'
    if k == 'pair': a, b = x[1], x[2]; return f'<div class="epair"><span>{P_(a[0])}<b>{a[1]}</b>{R}{a[2]:,}</span><i>+</i><span>{P_(b[0])}<b>{b[1]}</b>{R}{b[2]:,}</span></div><p class="cap">{e(x[3])}</p>' + act('Add both', f'Added, {R}{a[2] + b[2]:,}')
    if k == 'rows': return hd_(x[1]) + '<ul class="erow">' + ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span><em class="{c2}">{e(c1)}</em></li>' for a, b, c1, c2 in x[2]) + '</ul>' + act(x[3], x[4])
    if k == 'note': return f'<div class="enote"><span>{e(x[1])}</span><p>{e(x[2])}</p></div>' + act(x[3], x[4])
    if k == 'card': return f'<div class="ecard"><b class="av">{x[2]}</b><h4>{e(x[1])}</h4><dl>' + ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in x[3]) + '</dl></div>'
    if k == 'toggles': return hd_(x[1]) + '<ul class="etog">' + ''.join(f'<li><button type="button" role="switch" aria-checked="{"true" if v else "false"}">{e(t)}<i aria-hidden="true"></i></button></li>' for t, v in x[2]) + '</ul>'
    if k == 'steps': return hd_(x[1]) + '<ol class="estep">' + ''.join(f'<li style="--k:{i}">{e(t)}</li>' for i, t in enumerate(x[2])) + '</ol>'
    if k == 'split': t = sum(v for _, v in x[2]); return hd_(x[1]) + '<ul class="esplit">' + ''.join(f'<li><span>{e(a)}</span><b class="num">{"-" if v < 0 else ""}{R}{abs(v):,}</b></li>' for a, v in x[2]) + f'<li class="t"><span>{e(x[3])}</span><b class="num">{R}{t:,}</b></li></ul>'
    if k == 'slide': _, t, lo, hi, v, u, c = x; return f'<div class="calc1 esl" data-calc="{c}"><label><span>{e(t)}</span><b class="num v"></b></label><input type="range" min="{lo}" max="{hi}" step="{.5 if u == "kg" else 10 if u == R else 1}" value="{v}" aria-label="{e(t)}"><p class="o"></p></div>'
def stock1(k='modules', t='h2'):
    X, Y, a, b = B['stock']['cell']; dx, dy = B['stock']['dx'], B['stock']['dy']; hh = b * 1.142; G = [g for g, (_, n, _) in enumerate(GM) for _ in range(n)]; assert len(G) == len(M) == 26
    def cell(k, m):
        i, j = k % 7, k // 7; x, y = X + i * dx, Y + j * dy
        return f'<button type="button" class="dw" aria-expanded="false" aria-controls="file" data-m="{k}" data-c="{i}" data-g="{G[k]}" style="{pc((x, y, a, b))};--r:{7 - j}"><i style="background-position:{x / (1 - a) * 100:.3f}% {y / (1 - hh) * 100:.3f}%"></i><span>{e(SHORT.get(m[0], m[0]))}</span></button>'
    tpl = ''.join(f'<template data-m="{k}"><h3>{e(m[0])}</h3><p class="wt1">{e(MODS[m[0]][0])}</p><p class="en1"><span>Ends</span>{e(MODS[m[0]][1])}</p><div class="ex">{small(MODS[m[0]][2])}</div></template>' for k, m in enumerate(M))
    four = '<div class="four" data-w>' + ''.join(f'<div data-g="{g}"><b>{t}</b><span>{d}</span><div class="mlist">' + ''.join(f'<button type="button" data-m="{k}">{e(SHORT.get(m[0], m[0]))}</button>' for k, m in enumerate(M) if G[k] == g) + '</div></div>' for g, (t, n, d) in enumerate(GM)) + '</div>'
    return scene('dwr', px('stock', 'An oak cabinet of drawers in a dark green stockroom') + f'<div class="cel" style="--bw:{100 / a:.2f}%;--bh:{100 / hh:.2f}%">' + ''.join(cell(k, m) for k, m in enumerate(M)) + f'<a class="dw wd" href="features.html" style="{pc((X + 5 * dx, Y + 3 * dy, a * 2, b))}"><span>See all twenty-six</span></a></div>',
                 say(k, t=t), four + f'<aside class="file" id="file" role="region" aria-live="polite" aria-label="Part" hidden><div class="fin"></div><div class="fnav"><button type="button" class="fp1" aria-label="Previous part">{ARR}</button><span></span><button type="button" class="fp2" aria-label="Next part">{ARR}</button></div><button type="button" class="fx" aria-label="Close the drawer">{SHUT}</button></aside>{tpl}', 'modules')

# ---- 9. what stays yours: both answers on every tag, the keys show who holds them
HK = (.0997, .2244, .3486, .4728, .5970)
def keys1(k_='own', t='h2'):
    return scene('kys', px('door', 'A row of brass hooks on a wall beside a green shop door') + '<i class="dim" aria-hidden="true"></i><b class="opn1"><span class="o">Open</span><span class="r">Closed</span></b><ul>' + ''.join(f'<li style="left:{HK[k] * 100:.2f}%;--k:{k}"><span class="gst" aria-hidden="true">{img("art/x_key_gone.webp")}</span><span class="ky1">{img("art/x_key.webp")}</span><div class="tg"><small>{e(a)}</small><p class="own"><span>On top</span>{e(d)}</p><p class="ren"><span>Replaced</span>{e(b)}</p></div></li>' for k, (a, b, d) in enumerate(KY)) + '</ul>',
                 say(k_, t=t, more='<div class="flip1" role="group" aria-label="Replaced or on top"><button type="button" aria-pressed="false">Rip and replace</button><button type="button" aria-pressed="true">On top</button></div>'), '', 'ownership', 'data-own="1"')

# ---- 10. four consoles: what each is for, what is inside, a sample
def ground_of(p):
    m = Image.open(f'{D}/{p}').convert('RGB'); w, h = m.size; c = m.crop((int(w * .3), h - 6, w - 4, h - 1)).resize((1, 1)).getpixel((0, 0)); return '#%02x%02x%02x' % c
def work1(k_='work', t='h2'):
    L, Ph = (.3601, .1581, .5126, .5714), (.846, .4478, .115, .4438); n = ['s_desks_adv', 's_desks_pub', 's_desks_adm', 's_desks_tst']
    pic = ''.join(px(n[k], '', 'rm' + (' on' if k == 0 else ''), True, f'data-g="{k}"') for k in range(4)) + ''.join(f'<div class="wk{" on" if k == 0 else ""}" data-g="{k}"><div class="lp" style="{pc(L)};background:#f7f4ec;--cb:{max(8, 100 - 159.5 / (size(f"media/{a}.webp")[0] / size(f"media/{a}.webp")[1])):.2f}%"><div class="brw"><i></i><i></i><i></i><span>{e(nm)}</span></div>{img(f"media/{a}.webp", nm + " on a laptop", attr=two(a))}</div><div class="phs" style="{pc(Ph)}">{img(f"media/{b}.webp", nm + " on a phone")}</div></div>' for k, (s, nm, d, a, b, f) in enumerate(CASES))
    tabs = '<div class="wtabs" role="tablist" aria-label="Consoles">' + ''.join(f'<button type="button" role="tab" data-g="{k}" aria-selected="{"true" if k == 0 else "false"}" aria-controls="wp{k}"><b>{e(nm)}</b><span>{KIND[s]}</span></button>' for k, (s, nm, *_ ) in enumerate(CASES)) + '</div>'
    pan = '<div class="wpan">' + ''.join(f'<div class="wt{" on" if k == 0 else ""}" id="wp{k}" role="tabpanel" data-g="{k}"><p class="big1">{RESULT[s]}</p><dl class="fe"><div><dt>For</dt><dd>{e(WX[s][0])}</dd></div><div><dt>Inside</dt><dd>{e(WX[s][1])}</dd></div><div><dt>Sample</dt><dd>{e(WX[s][2])}</dd></div></dl><p class="cta"><a class="btn" href="{CASE_APP[s]}">Open it</a><button type="button" class="btn q nxt">Next console</button></p></div>' for k, (s, nm, *_ ) in enumerate(CASES)) + '</div>'
    return scene('wrk w4', pic, say(k_, tabs + pan, t=t), '', 'work')

# ---- 11. questions with their answers, 12. the letter, 13. the street at night
def board1(qa=None, h=None, i='questions', last=('Rather see it work?', 'Open the console with sample campaigns already inside.', START)):
    who = f'<div class="cd fnd" data-w style="--k:0">{img("media/help.webp", "A stamp and a stack of papers on the support desk")}<h3>Talk to a person</h3><p>Questions about a campaign, a placement or a payout go to support.</p><a class="btn q" href="/support">Open a ticket</a></div>'
    qs = ''.join(f'<div class="cd qa1{" open" if k == 0 else ""}" data-w style="--k:{k + 1}"><h3><button type="button" aria-expanded="{"true" if k == 0 else "false"}">{e(q)}{CHEV}</button></h3><p>{a}</p></div>' for k, (q, a) in enumerate(qa or QA))
    last = f'<div class="cd cdl" data-w style="--k:6"><h3>{e(last[0])}</h3><p>{e(last[1])}</p><a class="btn" href="{last[2]}">Launch Campaign</a></div>'
    return scene('brd qb', px('qboard', '') + f'<div class="cds">{who}{qs}{last}</div>', f'<div class="say" data-w><h2>{e(h)}</h2></div>' if h else say('questions'), '', i)
def letter1(k='demo', t='h2'):
    f = lambda a, x, b='': f'<label class="fq"><span>{a}</span>{x}</label><i class="dt">{b}</i> '
    form = ('<form class="demo1" data-w><p class="lh"><b>To RivinityADS</b><span>From your business</span></p><p class="fill">' + f('We are launching', opts("what", "What you are launching", ["a new shop", "a product", "a weekend offer", "an app", "an event", "a brand"])) + f('in', opts("where", "Where", ["Delhi and Mumbai", "Mumbai", "Delhi", "Bengaluru", "all of India"]), '.')
            + f('Each day we can spend \u20b9', '<input name="day" inputmode="numeric" aria-label="Daily budget in rupees" placeholder="500" maxlength="6" autocomplete="off">', '.') + f('We want', opts("goal", "Your goal", ["more website visits", "more sales", "more leads", "more people to know us"]), '.')
            + '</p><div class="end"><button class="btn" type="submit">Draft the campaign</button><output>Opens the campaign builder with your words in it.</output></div></form>')
    st3 = '<ol class="st3">' + ''.join(f'<li><i aria-hidden="true">{n}</i><b>{a}</b><span>{b}</span></li>' for n, (a, b) in enumerate((('It drafts the campaign', 'Goal, places, budget and ad.'), ('You test it', 'Four checks before it spends.'), ('We read it', 'Then it goes live.')), 1)) + '</ol>' + go('Have a website instead? Become a publisher', 'publishers.html')
    return scene('env1', px('envelope', 'An open kraft envelope on a wooden desk in the evening') + f'<div class="ltr"><div class="pap">{form}</div></div><i class="pkt" aria-hidden="true"></i>', sheet(k, st3, t), '', 'demo')
SHOPS = [('advertisers.html', 'Advertisers'), ('publishers.html', 'Publishers'), ('features.html', 'Features'), ('connects.html', 'How it connects'), ('consoles.html', 'Consoles'), ('about.html', 'About')]
MORE = [('ad-formats.html', 'Ad formats'), ('live-board.html', 'Live board'), ('contact.html', 'Contact'), ('/support', 'Support'), ('/login', 'Log in')]
def foot1():
    J = B['night']; pc4 = lambda q: ';'.join(f'{k}:{v * 100:.2f}%' for k, v in zip(('left', 'top', 'width', 'height'), q))
    cols = f'<div class="end0"><p class="big">Run the ad. <span>See the numbers.</span></p><p class="cta"><a class="btn" href="{START}">Launch Campaign</a><a class="mail" href="/signup">Become a publisher</a></p></div>' + ''.join(f'<div><h3>{GN[g]}</h3><ul>' + ''.join(f'<li><a href="{s}.html">{e(PR[s][0])}</a></li>' for s in L) + '</ul></div>' for g, L in GRP.items()) + '<div class="co"><h3>More</h3><ul>' + ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in SHOPS + MORE) + '</ul></div>'
    signs = ''.join(f'<a class="sgn" href="{u}" style="left:{s[1] * 100:.2f}%;top:{s[2] * 100:.2f}%;width:{s[3] * 100:.2f}%;height:{s[4] * 100:.2f}%;--sy:{(g[1] - s[2]) / s[4] * 100:.2f}%;--sh:{g[3] / s[4] * 100:.2f}%"><b>{t}</b></a>' for (u, t), s, g in zip(SHOPS, J['shops'], J['signs']))
    drk = ''.join(f'<i style="left:{x * 100 - .5:.2f}%;top:{y * 100 - .6:.2f}%;width:{w * 100 + 1:.2f}%;height:{h * 100 + 1.2:.2f}%;--k:{k}"></i>' for k, (x, y, w, h) in enumerate(J['windows']))
    return f'<footer class="ft1" data-n="After hours"><div class="cols1" data-w>{cols}</div><div class="nt1"><div class="nti">{px("night", "The same street at night, with every shop window lit")}<div class="drk" aria-hidden="true">{drk}</div><nav class="sgs" aria-label="More pages">{signs}</nav></div></div><div class="end1"><span>\u00a9 2026 RivinityADS. Sample campaigns and figures throughout.</span><a href="ad-formats.html">Ad formats</a><a href="live-board.html">Live board</a><a href="contact.html">Contact</a><a href="#top" class="up1">Back to the top{CHEV}</a></div></footer>'

def body(): return hero1() + store1() + inside() + town1() + till1() + rail1() + lawn1() + stock1() + keys1() + work1() + board1() + letter1()
drop = '<div class="drop" id="drop"><div class="w">' + ''.join(f'<div><h3>{GN[g]}</h3><ul>' + ''.join(f'<li><a href="{s}.html" data-d="{e(PX[s][2])}"><img src="art/o_{s}_s.webp" alt="" width="52" height="44" loading="lazy"><span><b>{e(PR[s][0])}</b><small>{e(PR[s][2])}</small></span></a></li>' for s in L) + '</ul></div>' for g, L in GRP.items()) + f'<div class="shelf"><img src="art/o_{ORDER12[0]}.webp" alt="" width="300" height="230" loading="lazy"><b>{e(PR[ORDER12[0]][0])}</b><span>{e(PX[ORDER12[0]][2])}</span>{go("About this tool", ORDER12[0] + ".html")}</div>' + '<p class="dmore">' + ''.join(go(t, u) for u, t in [('tools.html', 'All twelve tools'), ('features.html', 'All 26 parts'), ('live-board.html', 'The live board')]) + '</p></div></div>'
HERE = {'consoles.html': 'work', 'publishers.html': 'models', 'contact.html': 'demo'}
def shell(file, title, desc, body, home=False):
    cur = lambda u: ' aria-current="page"' if u == file else ''; pr = ' aria-current="true"' if file[:-5] in PR or file == 'tools.html' else ''
    dh = lambda x: f' data-here="{x}"' if home else ''; dm = START
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#f3f2eb"><link rel="icon" href="data:image/svg+xml,{html.escape(FAV)}">'
        f'<script>matchMedia("(prefers-reduced-motion:reduce)").matches||document.documentElement.classList.add("move")</script><link rel="preload" href="media/bricolage-grotesque-latin-opsz.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="home.css?{V}">{"" if home else f"<link rel=stylesheet href=sub.css?{V}><link rel=stylesheet href=more.css?{V}><link rel=stylesheet href=own.css?{V}><link rel=stylesheet href=nine.css?{V}>"}</head><body><a class="skip" href="#main">Skip to content</a>'
        f'<header class="bar"><div class="strip"><div class="w"><a class="logo" href="index.html" aria-label="RivinityADS home">{LOGO}RivinityADS</a><nav aria-label="Main"><i class="tag1" aria-hidden="true"></i><button type="button" aria-expanded="false" aria-controls="drop"{pr}{dh("products inside order counter")}>Tools{CHEV}</button>' + ''.join(f'<a href="{u}"{cur(u)}{dh(HERE.get(u, ""))}>{n}</a>' for u, n in NAV) + f'<a class="btn navd" href="{dm}">Launch Campaign</a></nav><div class="code"><span class="nm" aria-hidden="true"></span><div class="bars" role="group" aria-label="Sections of this page"></div></div><a class="lgn" href="/login">Log in</a><a class="btn" href="{dm}">Launch Campaign</a><button class="burger" type="button" aria-expanded="false"><i aria-hidden="true"></i><span>Menu</span></button></div>{drop}</div></header><div class="set" id="top"><main id="main">{body}</main>{foot1()}</div><script src="home.js?{V}" defer></script>{"" if home else f"<script src=sub.js?{V} defer></script><script src=more.js?{V} defer></script><script src=own.js?{V} defer></script><script src=nine.js?{V} defer></script>"}<script src=riv.js?{V} defer></script></body></html>')
ROUTES = lambda t: re.sub(r'href=(["\']?)(?!https?:|/|#|mailto:)([a-z0-9-]+)\.html', lambda m: 'href=' + m[1] + ('/' if m[2] == 'index' else '/' + m[2]), t)      # pages answer at /placements, not /placements.html
def write(file, *a, **k): t = ROUTES(shell(file, *a, **k)); os.makedirs(D + '/site', exist_ok=True); open(f'{D}/site/{file}', 'w', encoding='utf-8').write(t); return t
