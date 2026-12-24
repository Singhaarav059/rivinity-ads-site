# The scenes behind the first screens. Words: details.py. Looks: src/more.css. Behaviour: src/more.js. No layout is on more than three pages (python3 pages.py counts them)
from sets import *
from details import *
said = lambda a, b='', c='', more='', t='h2', cls='': f'<div class="say{" " + cls if cls else ""}" data-w><{t}>{a}' + (f' <span>{b}</span>' if b else '') + f'</{t}>' + (f'<p class="lead">{c}</p>' if c else '') + f'{more}</div>'
def one_ui(s): return '<div class="ui solo"><div class="nav1" aria-hidden="true"><b>' + LOGO + '</b>' + ''.join(f'<i{" class=on" if k == 0 else ""}>{e(n)}</i>' for k, n in enumerate(SCR[s][2])) + f'</div><div class="mn">{mn(s)}</div></div>'
# short labels over the objects of a set, each at its place on the wall (metres, as in studio/ads.py); they arrive one after another
TAGS = {'road': [('Test it', -.155, .90), ('Read it', .35, .84), ('Show it', .855, 1.02), ('Count it', 1.33, .86)], 'visit': [('Near the shop', -.02, 1.13), ('Seen on a page', .70, 1.36), ('Counted', 1.36, 1.02)], 'same': [('Your page', .30, 1.48), ('Your money', .98, .85), ('Your orders', 1.40, 1.03)]}
def tags(act): return '<div class="lbs9" aria-hidden="true">' + ''.join(f'<b style="left:{(x / 3.2 + .5) * 100:.2f}%;top:{(1.9 - z) / 1.8 * 100:.2f}%;--k:{k}">{t}</b>' for k, (t, x, z) in enumerate(TAGS.get(act, []))) + '</div>'
def film(act, a, b, c, items, i='', t='h2', more=''):
    li = ''.join(f'<li><b>{x}</b><span>{y}</span></li>' for x, y in items); return scene('flm f-' + act, px('s_film_' + act, ALT[act], '', t != 'h1', f'data-act="{act}"') + tags(act), said(a, b, c, f'<ul class="trio card">{li}</ul>{more}', t), '', i)
def fxd(x, name): return x.replace('<section class="sc', f'<section data-fx="{name}" class="sc', 1)
# photographs that fill what would be blank: (picture, how it is placed)
BENP = {'campaign-posting': ('s_film_plan', '66% 40%'), 'targeting': ('town', '62% 46%'), 'preflight': ('nx_preflight', '50% 74%'), 'campaign-reports': ('nx_campaign-reports', '50% 60%'), 'websites': ('nx_websites', '50% 50%'), 'placements': ('nx_placements', '50% 40%'), 'earnings': ('nx_earnings', '50% 78%'), 'live-delivery': ('nx_live-delivery', '50% 50%'), 'wallet': ('s_b2b', '88% 82%'), 'conversions': ('nx_conversions', '50% 60%'), 'live-board': ('s_film_road', '70% 80%'), 'about': ('s_film_visit', '94% 60%')}
QP = {'placements': ('nx_placements', '50% 40%'), 'statistics': ('nx_statistics', '50% 50%'), 'publishers': ('s_blocks_multi-vendor', '86% 70%'), 'live-delivery': ('nx_live-delivery', '50% 50%'), 'consoles': ('s_film_same', '66% 60%'), 'features': ('s_switches_on', '80% 40%')}
RP = {'campaign-reports': ('s_lay_campaign-reports', '0% 20%'), 'campaign-review': ('nx_campaign-review', '50% 40%'), 'placements': ('s_film_same', '62% 60%')}
CP = {'preflight': 's_bare_self-checkout', 'campaign-review': 's_bare_quick-commerce', 'live-board': 's_bare_models'}
MIRROR = ('earnings', 'wallet', 'statistics', 'campaign-reports', 'consoles', 'connects', 'campaign-review', 'targeting', 'advertisers')
NAME7 = {'ben': 'Details', 'tri': 'Who sees what', 'stp': 'How it works', 'rul': 'Try it', 'crd': 'Questions', 'cht': 'Questions', 'acc': 'Questions', 'wir': 'Connections', 'lay': 'On paper', 'dev': 'The screen', 'day': 'A day', 'cmp': 'Before and after', 'nxt': 'Next door'}
ID7 = {'dev': 'screen'}

PF = lambda n: f'art/{n}.webp' if n.startswith('nx_') else f'art/x_{n}_m.webp'
def photo(q, c=''): n, at = q; return f'<i class="ph7{" " + c if c else ""}" style="background-image:url({PF(n)});background-position:{at}" aria-hidden="true"></i>'

def sec7(kind, s, k, body, cls='', fx=''):
    a, b, c = T7[s]; return f'<section class="sc {cls}x7 x7-{kind}{" rv" if s in MIRROR else ""}" id="{ID7.get(kind, kind)}" data-n="{NAME7[kind]}" data-fx="{fx}" style="--lt:{a};--dk:{b};--ac:{c}">{body}</section>'

hd7 = lambda h, p, cls='': f'<div class="h7{" " + cls if cls else ""}" data-w><h2>{h}</h2><p>{p}</p></div>'

rows7 = lambda L: '<dl class="r7">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in L) + '</dl>'

def bit(w):
    t, v = w
    if t == 'rows': return rows7(v)
    if t == 'chips': return '<p class="c7">' + ''.join(f'<span>{x}</span>' for x in v) + '</p>'
    if t == 'msg': return f'<div class="m7"><p>{v[0]}</p><p>{v[1]}</p></div>'
    if t == 'num': return f'<p class="n7"><b class="num">{v[0]}</b>{v[1]}</p>'
    if t == 'bar': return f'<div class="b7"><p>{v[0]}</p><i style="--p:{v[1]}%"></i></div>'
    if t == 'sw': return '<div class="s7">' + ''.join(f'<button type="button" role="switch" aria-checked="{"true" if o else "false"}"><span>{x}</span><i></i></button>' for x, o in v) + '</div>'

def ben(s, k, fx):
    h, p, L = BEN[s]; n = len(L)
    return sec7('ben', s, k, cls={'campaign-posting': 'v2 ', 'campaign-reports': 'v2 ', 'about': 'v2 ', 'earnings': 'v3 ', 'preflight': 'v3 ', 'targeting': 'v3 ', 'conversions': 'v4 ', 'live-delivery': 'v4 ', 'websites': 'v4 '}.get(s, ''), body=f'<div class="g7 g7-{n}" data-w><div class="hp7">{hd7(h, p)}{photo(BENP[s])}</div>' + ''.join(f'<article style="--k:{i}"><h3>{a}</h3><p>{b}</p>{bit(w)}</article>' for i, (a, b, w) in enumerate(L)) + '</div>', fx=fx)

TH = lambda L: '<ul class="th7">' + ''.join(f'<li>{img(f"media/{f}.webp")}<span>{n}</span><b>{v}</b></li>' for f, n, v in L) + '</ul>'

TL7 = lambda L: '<ul class="tk7">' + ''.join(f'<li class="{c}"><i></i><span>{n}</span><b>{v}</b></li>' for n, v, c in L) + '</ul>'

NM = lambda L: '<div class="nm7">' + ''.join(f'<p><span>{a}</span><b>{b}</b></p>' for a, b in L) + '</div>'

BT = lambda h, L: f'<table class="bt7"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in L) + '</tbody></table>'

PC7 = lambda f, a, b: f'<div class="ad7"><p>{a}</p>{img(f"media/{f}.webp")}<span>{b}</span></div>'
SCRN = {
 ('preflight', 0): PC7('a_native', 'dailynews.com', 'In the feed, 1.91:1'),
 ('preflight', 1): '<div class="ab7"><div><b>A</b>' + img('media/a_native.webp') + '<span>Four of four</span></div><div class="no"><b>B</b>' + img('media/a_wrong.webp') + '<span>Fix the size</span></div></div>',
 ('preflight', 2): TL7([('Size', 'Passed', 'ok'), ('Format', 'Passed', 'ok'), ('Policy', 'Passed', 'ok'), ('Landing page', 'Opens', 'ok'), ('Variant B', '320 x 250', 'now')]),
 ('campaign-review', 0): '<p class="eta7"><b>9</b>minutes in review</p>' + TL7([('Sent', '10:09', 'ok'), ('Four checks', 'Passed', 'ok'), ('A person reads it', 'Now', 'now'), ('Answer', 'Soon', '')]),
 ('campaign-review', 1): PC7('a_cafe', 'Corner Roast', 'Two cities, 25 km') + TL7([('Checks', '8 of 8', 'ok'), ('Landing page', 'Opens', 'ok')]),
 ('campaign-review', 2): NM([('Waiting', '3'), ('Oldest', '9 min'), ('Approved', '14'), ('Sent back', '2')]) + BT(('Campaign', 'From', 'Checks', 'Waiting'), [('Store opening', 'Corner Roast', '8 of 8', '<em class="ltx">9 min</em>'), ('Serum launch', 'Nila Botanics', '4 of 4', '6 min'), ('Free trial', 'LedgerLeaf', '8 of 8', '2 min')]),
 ('publishers', 0): PC7('a_native', 'dailynews.com', 'Between two stories'),
 ('publishers', 1): NM([('Impressions', '18,420'), ('Clicks', '214'), ('CTR', '1.16%'), ('Earned', R + '1,245')]) + BT(('Slot', 'Views', 'Clicks', 'Earned'), [('Header', '9,100', '58', R + '410.20'), ('In the feed', '6,820', '121', R + '565.30'), ('Social bar', '2,500', '35', R + '270.00')]),
 ('publishers', 2): '<p class="sl7">Store opening</p>' + TL7([('Impressions', '58,240', 'ok'), ('Clicks', '432', 'ok'), ('Spend', R + '1,296', 'now')]) + rows7([('Cities', 'Two')]),
}

def tri(s, k, fx):
    h, p, L = TRI[s]; D = lambda i, x: f'<figure class="f7 f7-{x[1]}" style="--k:{i}"><div class="d7"><div><h3>{x[2]}</h3>{SCRN.get((s, i)) or rows7(x[3])}<span class="go7">{x[4]}</span></div></div><figcaption><b>{x[0]}</b>{x[5]}</figcaption></figure>'
    return sec7('tri', s, k, f'<div class="vp"><div class="pic">{px({"preflight": "s_bare_self-checkout", "campaign-review": "s_bare_quick-commerce", "publishers": "s_bare_models"}[s], "")}</div></div>' + hd7(h, p) + '<div class="t7" data-w>' + ''.join(D(i, x) for i, x in enumerate(L)) + '</div>', fx=fx)

def stp(s, k, fx):
    h, p, L = STP[s]
    li = ''.join(f'<li><button type="button" aria-pressed="{"true" if i == 0 else "false"}"><b>{a}</b><span>{b}</span></button></li>' for i, (a, b, *_) in enumerate(L))
    pn = ''.join(f'<article class="p7{" on" if i == 0 else ""}"><h3>{t}</h3>{rows7(r)}<p>{f}</p></article>' for i, (_, _, t, r, f) in enumerate(L))
    return sec7('stp', s, k, f'<div class="l7" data-w>{hd7(h, p)}<ol>{li}</ol></div><div class="k7" data-w>{pn}</div>', fx=fx)

def day(s, k, fx):
    h, p, act, L = DAY[s]
    li = ''.join(f'<li><button type="button" aria-pressed="{"true" if i == 0 else "false"}"><time>{a}{" min" if a.isdigit() else ""}</time><b>{b}</b><span>{c}</span></button></li>' for i, (a, b, c) in enumerate(L))
    return sec7('day', s, k, f'<div class="vp"><div class="pic">{px("s_film_" + act, ALT[act], "", True, "data-act=" + chr(34) + act + chr(34))}</div></div>{hd7(h, p, "card")}<ol class="y7" data-w>{li}</ol>', f'flm f-{act} ', fx)

def lay(s, k, fx):
    h, p, L = LAY[s]
    P = ''.join(f'<article style="--k:{i}"><header><h3>{a}</h3><span>{b}</span></header>{rows7(r)}<footer>{f}</footer></article>' for i, (a, b, r, f) in enumerate(L))
    return sec7('lay', s, k, cls='k3 ' if s == 'campaign-reports' else '', body=f'<div class="vp"><div class="pic">{px("s_lay_" + s, "")}</div></div>{hd7(h, p, "card")}<div class="pp7" data-w>{P}</div>', fx=fx)

def cmp_(s, k, fx):
    h, p, a, b, L = CMP[s]; col = lambda j: ''.join(f'<li>{r[j]}</li>' for r in L)
    return sec7('cmp', s, k, f'{hd7(h, p)}<div class="q7" data-w style="--c:50%"><div class="qa7"><h3>{a}</h3><ul>{col(0)}</ul></div><div class="qb7"><h3>{b}</h3><ul>{col(1)}</ul></div><input type="range" min="8" max="92" value="50" aria-label="Drag to compare"><i aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 6l-5 6 5 6M15 6l5 6-5 6"/></svg></i></div>', fx=fx)

def dev(s, k, fx, ui):
    n, g, line, h, lead, *_ = PR[s]; C = DEV[s]; c = lambda i: f'<li><b>{C[i][0]}</b><span>{C[i][1]}</span></li>'
    return sec7('dev', s, k, f'{hd7(e(h), e(lead))}<div class="w7" data-w><ul>{c(0)}{c(1)}</ul><div class="scr">{ui(s)}</div><ul>{c(2)}{c(3)}</ul></div>', 'dev ', fx)

def rul(s, k, fx):
    h, p, L = RUL[s]; r, l, lo, hi, v, u, res, note = PR[s][6]
    return sec7('rul', s, k, f'<div class="l7" data-w>{hd7(h, p)}{photo(RP[s])}<div class="z7"><div class="rl1" data-rule="{r}" data-unit="{e(u)}"><label for="rule"><span>{e(l)}</span><b class="num"></b></label><input id="rule" type="range" min="{lo}" max="{hi}" value="{v}"></div><p class="rs1" aria-live="polite"><span>{e(res)}</span><b class="num"></b></p><p class="nt7">{e(note)} Sample figures.</p></div></div><ul class="v7" data-w>' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in L) + '</ul>', fx=fx)

def wir(s, k, fx):
    h, p, rec, L = WIR[s]
    N = ''.join(f'<a class="wn{i}" href="{x}.html">{img(f"art/o_{x}_s.webp")}<span><b>{e(PR[x][0])}</b>{t}</span></a>' for i, (x, t) in enumerate(L))
    return sec7('wir', s, k, f'{hd7(h, p)}<div class="e7" data-w><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M34 22C44 22 42 50 50 50"/><path d="M34 78C44 78 42 50 50 50"/><path d="M66 22C56 22 58 50 50 50"/><path d="M66 78C56 78 58 50 50 50"/></svg><p class="rc6"><span>One record</span><b>{rec}</b></p>{N}</div>', fx=fx)

def cht(s, k, fx):
    return sec7('cht', s, k, f'{hd7(*QH[s])}<div class="i7" data-w><div class="j7" role="group" aria-label="Questions">' + ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{e(q)}</button>' for i, (q, _) in enumerate(QA7[s])) + f'</div><div class="u7" aria-live="polite" style="background-image:url({PF(CP[s])})">' + ''.join(f'<div class="{"on" if i == 0 else ""}"><p class="me7">{e(q)}</p><p class="us7">{e(a)}</p></div>' for i, (q, a) in enumerate(QA7[s])) + f'<p class="cta">{LAUNCH}</p></div></div>', fx=fx)

def crd(s, k, fx):
    return sec7('crd', s, k, f'{hd7(*QH[s])}<div class="o7" data-w>' + ''.join(f'<button type="button" aria-expanded="{"true" if i == 0 else "false"}" style="--k:{i}"><b>{e(q)}</b><span>{e(a)}</span>{photo(QP[s])}</button>' for i, (q, a) in enumerate(QA7[s])) + '</div>', fx=fx)

def acc(s, k, fx):
    return sec7('acc', s, k, '<div class="a7" data-w><div class="hp7">' + hd7(*QH[s]) + photo(QP[s]) + '</div>' + ''.join(f'<article><h3>{e(q)}</h3><p>{e(a)}</p></article>' for q, a in QA7[s]) + ('<article class="ask7"><h3>Something else?</h3><p>Open a ticket and a person answers.</p><a class="btn pri" href="contact.html">Ask us</a></article>') + '</div>', fx=fx)

ADD7 = {'campaign-posting': 'Write the brief, the ad and the budget.', 'targeting': 'Cities, PIN codes and a radius on the map.', 'preflight': 'Four checks before it spends.', 'campaign-reports': 'Views, clicks, CTR and spend.', 'websites': 'Prove the site is yours, once.', 'placements': 'A named slot and one line of code.', 'statistics': 'Which slot does the work.', 'earnings': 'What is ready, and when it is paid.', 'campaign-review': 'A person reads it before it runs.', 'live-delivery': 'The ad that fits, in the slot that is open.', 'wallet': 'One balance for every campaign.', 'conversions': 'What happened after the tap.'}

def nxt(s, k, fx):
    P = lambda r: f'<picture><source media="(max-width:900px)" srcset="art/nx_{r}_w.webp"><img src="art/nx_{r}.webp" width="1080" height="1200" alt="" loading="lazy" decoding="async"></picture>'
    return sec7('nxt', s, k, hd7('Goes well with.', f'{e(PR[s][0])} works from the same records as these three.') + '<div class="x3" data-w>' + ''.join(f'<a href="{r}.html"><span class="xp">{P(r)}</span><span class="xt"><b>{e(PR[r][0])}</b>{e(ADD7[r])}</span></a>' for r in PR[s][7]) + '</div>', fx=fx)

KIND7 = {'ben': ben, 'tri': tri, 'stp': stp, 'day': day, 'lay': lay, 'cmp': cmp_, 'rul': rul, 'wir': wir, 'cht': cht, 'crd': crd, 'acc': acc}

# ---- five cards side by side: advertisers, and the seven formats
def five1():
    C = ''.join(f'<article class="card c-{a}"><i style="background-image:url(art/x_s_trades_{a}_m.webp)" role="img" aria-label="{b}"></i><h3>{b}</h3><dl>' + ''.join(f'<div><dt>{h}</dt><dd>{x}</dd></div>' for h, x in (('Goal', e(f[0][1])), ('Formats', e(f[1][1])), ('Tip', TIP[a]))) + f'</dl><a href="{l}.html">Starts with {e(PR[l][0])}</a></article>' for a, b, _, d, f, l in IND)
    return scene('fv6', '<i class="wl6" aria-hidden="true"></i>', '<div class="say" data-w><h2>Five kinds of campaign, compared.</h2><p class="lead">What each one is after, and what usually works.</p></div>', f'<div class="fvs" data-w>{C}</div>', 'compare', 'data-n="Side by side"')
TIP = {'fashion': 'Say when it ends', 'beauty': 'Test two headlines', 'electronics': 'Count the sign-ups', 'grocery': 'Evenings, 5 km', 'wholesale': 'One report for each'}
def seven1():
    C = ''.join(f'<article class="card"><i class="im7f"><img src="media/{f[2]}.webp" alt="{f[1]} ad" loading="lazy"></i><h3>{f[1]}</h3><p>{f[3]}</p><dl><div><dt>Best for</dt><dd>{f[4]}</dd></div><div><dt>Where</dt><dd>{f[5]}</dd></div></dl></article>' for f in FM)
    return scene('fv6 fv7', '<i class="wl6" aria-hidden="true"></i>', '<div class="say" data-w><h2>Seven formats, side by side.</h2><p class="lead">What each one is good at, and where it stands.</p></div>', f'<div class="fvs" data-w>{C}</div>', 'compare', 'data-n="Side by side"')
# ---- the same shelf, twice
def two1():
    side = lambda k, t, s: f'<article class="card tw{k}"><i style="background-image:url(art/x_s_binders{"_empty" if k == 0 else ""}_m.webp)" role="img" aria-label="{s}"></i><div><h3>{t}</h3><dl>' + ''.join(f'<div><dt>{r[0]}</dt><dd>{r[1 + k]}</dd></div>' for r in KY) + '</dl></div></article>'
    return scene('fv6 two6', '<i class="wl6" aria-hidden="true"></i>', '<div class="say" data-w><h2>Replaced, or on top.</h2><p class="lead">The same five things, handled two ways.</p></div>', '<div class="fvs" data-w>' + side(0, 'Rip and replace', 'An empty shelf') + side(1, 'With RivinityADS', 'A shelf with four binders') + '</div>', 'compare', 'data-n="Compared"')
