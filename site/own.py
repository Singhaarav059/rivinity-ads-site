# Scenes that belong to one or two pages and are built from the tool's own job, and further ways to ask questions, show a screen or try a rule.
# Look: src/own.css and src/nine.css. Behaviour: src/own.js and src/nine.js. Figures follow brand.py. Sample records.
from scenes import *

def sec8(kind, s, name, body, fx, i=''):
    a, b, c = T7[s]; return f'<section class="sc x7 x8 x8-{kind}"{f" id={i}" if i else ""} data-n="{name}" data-fx="{fx}" style="--lt:{a};--dk:{b};--ac:{c}">{body}</section>'

G = lambda f, alt='': img(f'media/{f}.webp', alt)

O = lambda s: img(f'art/o_{s}.webp')

press = lambda on: f'aria-pressed="{"true" if on else "false"}"'

seg = lambda L, label, cls='': f'<div class="sg8 {cls}" role="group" aria-label="{label}">' + ''.join(f'<button type="button" {press(i == 0)}>{x}</button>' for i, x in enumerate(L)) + '</div>'

def sec9(kind, s, name, body, fx, i='', cls=''):
    a, b, c = T7[s]; q = ' id="' + i + '"' if i else ''; return f'<section class="sc x7 x8 x9-{kind}{" " + cls if cls else ""}"{q} data-n="{name}" data-fx="{fx}" style="--lt:{a};--dk:{b};--ac:{c}">{body}</section>'

QP9 = {'campaign-posting': ('nx_campaign-posting', '50% 40%'), 'conversions': ('nx_conversions', '50% 60%'), 'tools': ('s_wall', '84% 40%')}

def deck9(s, k, fx):
    Q = QA7[s]
    cards = ''.join(f'<article data-i="{i}" style="--z:{i}"{"" if i == 0 else " aria-hidden=true"}><h3>{e(q)}</h3><p>{e(a)}</p></article>' for i, (q, a) in enumerate(Q))
    li = ''.join(f'<li><button type="button" {press(i == 0)}>{e(q)}</button></li>' for i, (q, _) in enumerate(Q))
    return sec9('deck', s, 'Questions', hd7(*QH[s]) + f'<div class="a8" data-w><div class="dl9x"><ol>{li}</ol></div><div class="ds9" aria-live="polite">{cards}<button type="button" class="btn nx9">Next card</button></div></div>', fx, 'crd')

def lines9(s, k, fx):
    return sec9('lines', s, 'Questions', hd7(*QH[s]) + '<dl class="a8" data-w>' + ''.join(f'<div style="--k:{i}"><dt>{e(q)}</dt><dd>{e(a)}</dd></div>' for i, (q, a) in enumerate(QA7[s])) + '</dl>', fx, 'crd')

def tiles9(s, k, fx):
    return sec9('tiles', s, 'Questions', '<div class="mo9" data-w>' + hd7(*QH[s]) + photo(QP9[s]) + ''.join(f'<article class="mq{i}" style="--k:{i}"><h3>{e(q)}</h3><p>{e(a)}</p></article>' for i, (q, a) in enumerate(QA7[s])) + '</div>', fx, 'crd')

def roll9(s, k, fx):
    return sec9('roll', s, 'Questions', hd7(*QH[s]) + '<div class="ro9" data-w><i class="cy9" aria-hidden="true"></i><div class="pa9">' + ''.join(f'<article style="--k:{i}"><h3>{e(q)}</h3><p>{e(a)}</p></article>' for i, (q, a) in enumerate(QA7[s])) + '</div></div>' + f'<p class="el9"><span><b>Something else?</b>Open a ticket and a person answers.</span><a class="btn" href="contact.html">Ask us</a></p>', fx, 'crd')

def full9(h, s): i = h.index('<div class="mid">'); j = h.index('<div class="t1">'); return h[:i] + '<div class="mid">' + big9(s) + '</div>' + h[j:]

def big9(s):
    """the middle of the dashboard, drawn for the size it has here"""
    im = lambda f, n: img(f'media/{f}.webp', n)
    if s == 'campaign-posting':
        T = [('a_cafe', 'Native', '1,500', 'Ready'), ('a_social', 'Social bar', '1,100', 'Ready'), ('a_push', 'Push', '600', 'Checking')]
        return '<div class="bg9 bc9l"><div class="pr9"><b class="av9">CR</b><h4>Store opening</h4><p>Corner Roast, 14 days</p><p class="sz9"><span>Delhi</span><span>Mumbai</span><span><b>25</b> km</span></p>' + rows7([('Budget', R + '50,000'), ('Goal', 'Visits'), ('Starts', '12 December')]) + '</div><div class="go9"><h4>Ads in this campaign</h4><div>' + ''.join(f'<figure>{im(f, n)}<figcaption><b>{n}</b><span>{R}{p} a day</span><em>{w}</em></figcaption></figure>' for f, n, p, w in T) + '</div></div></div>'
    if s == 'campaign-review':
        L = [('Sent', '10:09', 'd'), ('Checks', '8 of 8 passed', 'd'), ('Being read', 'Words and picture', 'n'), ('Landing page', 'Next', ''), ('Answer', 'Before 10:24', '')]; P = [('Size', 'Fits', 1), ('Format', 'Right', 1), ('Policy', 'Clear', 1), ('Landing page', 'Opens', 1), ('Places', 'To read', 0), ('Words', 'To read', 0)]
        return '<div class="bg9 bq9"><div class="rn9"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="44"/><circle class="v" cx="50" cy="50" r="44" pathLength="100"/></svg><p><b class="num">5:40</b>to the target</p></div><ol>' + ''.join(f'<li class="{c}"><b>{a}</b><span>{b}</span></li>' for a, b, c in L) + '</ol><div class="pk9"><h4>Store opening</h4><ul>' + ''.join(f'<li class="{"d" if d else ""}"><i></i>{a}<span>{b}</span></li>' for a, b, d in P) + '</ul></div></div>'
    T = [('a_native', 'Native', '1.91:1'), ('a_display', 'Display', '300 x 250'), ('a_video', 'Video', '16:9'), ('a_push', 'Push', 'Text'), ('a_social', 'Social bar', 'Floating'), ('a_pop', 'Popunder', 'A page')]
    return '<div class="bg9 bs9"><div class="tl9g">' + ''.join(f'<figure>{im(f, n)}<figcaption><b>{n}</b><span>{p}</span></figcaption></figure>' for f, n, p in T) + '</div><div class="tt9"><h4>Four checks</h4>' + rows7([('Size', 'Fits'), ('Format', 'Right'), ('Policy', 'Clear')]) + '<p>Page<b class="num">Opens</b></p><em>Everything passes. Ready to send.</em></div></div>'


def tour9(s, ui, fx):
    n, g, line, h, lead, *_ = PR[s]; C = DEV[s]
    return sec9('tour', s, 'The screen', hd7(e(h), e(lead)) + '<div class="tn9" data-w role="group" aria-label="Parts of the screen">' + ''.join(f'<button type="button" {press(i == 0)}><b>{a}</b><span>{b}</span></button>' for i, (a, b) in enumerate(C)) + f'</div><div class="ts9"><div class="scr">{full9(ui(s), s)}</div><i class="sp9" aria-hidden="true"></i></div>', fx, 'screen', 'dev')

def rule9(s, k, fx):
    h, p, L = RUL[s]; r, l, lo, hi, v, u, res, note = PR[s][6]
    return sec9('rule', s, 'Your rule', hd7(h, p) + f'<div class="a8" data-w><div class="rl1 eq9" data-rule="{r}" data-unit="{e(u)}"><label for="rule"><span>{e(l)}</span><b class="num"></b></label><p class="sb9"><button type="button" data-d="-1" aria-label="Less">&minus;</button><button type="button" data-d="1" aria-label="More">+</button></p><input id="rule" type="range" min="{lo}" max="{hi}" value="{v}"></div><p class="rs1" aria-live="polite"><span>{e(res)}</span><b class="num"></b></p><p class="nt7">{e(note)} Sample figures.</p><ul class="rw9">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in L) + '</ul></div>', fx)

def ruler9(s, k, fx):
    h, p, L = RUL[s]; r, l, lo, hi, v, u, res, note = PR[s][6]
    l, lo, hi, v, u, res, note = 'Hours each day', 1, 24, 6, ' hours', 'Each hour may spend', f'From {R}3,571 a day.'; r = 'hours'; hrs = ''.join(f'<span style="--m:{m * 12.5}">{m}:00</span>' for m in range(0, 25, 3))
    return sec9('ruler', s, 'Your rule', hd7(h, p) + f'<div class="a8" data-w><div class="tp9x"><div class="rl1" data-rule="{r}" data-unit="{e(u)}"><label for="rule"><span>{e(l)}</span><b class="num"></b></label><input id="rule" type="range" min="{lo}" max="{hi}" value="{v}"></div><p class="rs1" aria-live="polite"><span>{e(res)}</span><b class="num"></b></p></div><div class="dy9"><div class="bk9"></div><div class="hr9" aria-hidden="true">{hrs}</div></div><ul class="rw9">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in L) + f'</ul><p class="nt7">{e(note)} Sample figures.</p></div>', fx)

def band9(s, k, fx):
    B = ''.join(f'<a href="{x}.html" style="--k:{i};--b1:{T7[x][0]};--b2:{T7[x][1]}"><b>{e(PR[x][0])}</b><span>{ADD7[x]}<em>About this tool</em></span><i>{img(f"art/o_{x}.webp")}</i></a>' for i, x in enumerate(PR[s][7][:3]))
    return sec9('band', s, 'Next door', hd7('Goes hand in hand with.', f'{e(PR[s][0])} works from the same records as these three.') + f'<div class="bd9" data-w>{B}</div>', fx)

def next8(s):
    at = {q[0]: (b, *q[1:5]) for b in (1, 2) for q in home.B[f'street{b}']['shops']}
    def shop(x, own):
        b, X, Y, W, H = at[x]; z = 1 / W; return f'<a class="fa8{" me9" if own else ""}" href="{x + ".html" if not own else "#top"}" style="--z:{z:.4f};--px:{X / (1 - W) * 100:.3f}%;background-image:url(art/x_side{b}.webp)"><b class="sg9{" dk" if x in home.DARK else ""}">{e(STREET.get(x, PR[x][0]))}</b><span class="tx9"><b>{"You are here" if own else e(PR[x][0])}</b>{e(PR[x][4]) if own else ADD7[x]}</span></a>'
    return sec8('next', s, 'Next door', hd7('Next door on the same street.', 'They read the same campaigns, slots and numbers.', 'card') + '<div class="fs9" data-w>' + shop(s, True) + ''.join(shop(x, False) for x in PR[s][7][:3]) + '</div>', 'pan')

# ---- earnings: a month runs out into three slots
def flow8(s, fx):
    N = [('In the feed', 565.30, [('Impressions', '6,820'), ('For a thousand', f'{R}82.89')], 'Native, 121 clicks'), ('Header', 410.20, [('Impressions', '9,100'), ('For a thousand', f'{R}45.08')], 'Banner, 58 clicks'), ('Social bar', 270.00, [('Impressions', '2,500'), ('For a thousand', f'{R}108.00')], 'Floating, 35 clicks')]
    W = [n[1] for n in N]; bands = []; k = 400 / sum(W); y0 = 50; y1 = [0, 232, 412]
    for w, z in zip(W, y1): t = w * k; bands.append(f'<path d="M0 {y0:.1f}C460 {y0:.1f} 540 {z} 1000 {z}V{z + t:.1f}C540 {z + t:.1f} 460 {y0 + t:.1f} 0 {y0 + t:.1f}Z"/>'); y0 += t
    side = ''.join(f'<button type="button" class="fn8" {press(i == 0)} style="--k:{i}"><span>{n}</span><b class="num">{R}{v:,.2f}</b>{rows7(r)}<small>{f}</small></button>' for i, (n, v, r, f) in enumerate(N))
    return sec8('flow', s, 'The money', hd7('Where the month came from.', 'One site, three slots. The busiest one is not the one that earns most.') + f'<div class="a8" data-w><div class="fb8"><div class="fg8">{G("a_native", "A native ad")}{G("a_social", "A social bar")}</div><span>dailynews.com, this month</span><b class="num">{R}1,245.50</b></div><svg viewBox="0 0 1000 500" preserveAspectRatio="none" aria-hidden="true">{"".join(bands)}</svg><div class="fs8">{side}</div></div>', fx)

# ---- earnings: the month on a calendar
def cal8(s, fx):
    EV = {1: ('Two slots start', 'The header and the feed go live after the site is approved. The first ad shows the same morning.', [('Slots', '2'), ('First week', f'{R}214')]), 8: ('A third slot', 'A social bar joins them. Fewer views than the header, a better rate for each thousand.', [('Slots', '3'), ('Second week', f'{R}309')]), 18: ('Best day', 'A long story is shared and the feed slot has its best evening so far.', [('In the feed', f'{R}31.40'), ('Clicks', '9')]), 30: ('Month closed', 'Every slot adds up to one number. The statement is ready the next morning.', [('Impressions', '18,420'), ('Balance', f'{R}1,245.50')]), 35: ('Paid', 'By UPI, with the statement beside it. The balance starts again.', [('Method', 'UPI'), ('Amount', f'{R}1,245.50')])}
    dn = ''.join(f'<span>{d}</span>' for d in ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'))
    cells = ''.join((f'<button type="button" {press(d == 1)} data-d="{d}"><time>{d if d < 31 else d - 30}</time><b>{EV[d][0]}</b></button>' if d in EV else f'<i class="{"nx" if d > 30 else ""}">{d if d < 31 else d - 30}</i>') for d in range(1, 36))
    tx = ''.join(f'<article data-d="{d}" class="{"on" if d == 1 else ""}"><small>{d if d < 31 else d - 30} {"June" if d < 31 else "July"}</small><h3>{a}</h3><p>{b}</p>{rows7(r)}</article>' for d, (a, b, r) in EV.items())
    return sec8('cal', s, 'One month', hd7('From the first ad to the payout.', 'Five days that matter. The other thirty look after themselves.') + f'<div class="a8" data-w><div class="mo8"><p class="mh8"><b>June</b><span>dailynews.com</span></p><div class="dn8">{dn}</div><div class="cg8">{cells}</div></div><div class="ev8" aria-live="polite">{tx}</div></div>', fx)

# ---- campaign review: a campaign moves across the board
def board8(s, fx):
    C = [('Sent', 'The ad, the places, the budget and the page.', [('Free trial', 'LedgerLeaf', 'a_display')]), ('Checked', 'Size, format, policy and landing page.', [('Serum launch', 'Nila Botanics', 'a_native')]), ('Read', 'A person opens it and looks at all of it.', [('Weekly box', 'Daily Crate', 'a_push'), ('Now in Khar', 'Corner Roast', 'a_cafe')]), ('Live', 'The first open slot that fits takes it.', [('Shoe launch', 'Stridewell', 'a_video'), ('Invoices', 'LedgerLeaf', 'a_ledger')])]
    ST = [['Sent at 10:09', 'Two cities, two formats'], ['8 of 8 checks passed', 'One image was fixed first'], ['Words, picture, page', 'Nothing to change'], ['Approved at 10:21', 'On dailynews.com at 10:24']]
    col = ''.join(f'<div class="bc8"><h3>{h}</h3><p>{p}</p><div class="bl8">' + ('<article class="me8">' + G('a_social', 'A social bar ad') + '<b>Store opening</b>' + ''.join(f'<ul data-k="{j}"{"" if j == 0 else " hidden"}>' + ''.join(f'<li>{x}</li>' for x in t) + '</ul>' for j, t in enumerate(ST)) + '<button type="button" class="btn mv8"><span>Run the checks</span></button></article>' if i == 0 else '') + ''.join(f'<article>{G(f, n)}<div><b>{n}</b><span>{d}</span></div></article>' for n, d, f in L) + '</div></div>' for i, (h, p, L) in enumerate(C))
    return sec8('board', s, 'The desk', hd7('A campaign, from sent to live.', 'Move the card and see what the review desk sees at each step.') + f'<div class="a8" data-w>{col}</div>', fx)

# ---- campaign review: five hands, twelve minutes
def gantt8(s, fx):
    L = [('You', 0, 1, 'Press send. The campaign, both ads and the landing page go together.'), ('Size and format', 1, 2, 'Each picture is measured against the slot it was made for.'), ('Policy and page', 2, 4, 'The words are read against the policy. The landing page has to open.'), ('The queue', 4, 8, 'Two campaigns came first. The oldest is always on top.'), ('The reviewer', 8, 12, 'Opens it, reads it, looks at the page and presses approve.')]
    rows = ''.join(f'<div class="gr8" data-a="{a}" data-b="{b}" style="--a:{a};--b:{b}"><b>{n}</b><div><i></i></div></div>' for n, a, b, _ in L); tx = ''.join(f'<p data-i="{i}"{"" if i == 0 else " hidden"}><b>{n}.</b> {t}</p>' for i, (n, _, _, t) in enumerate(L))
    return sec8('gantt', s, 'Minute by minute', hd7('Twelve minutes, five hands.', 'Store opening, from send to approved. Drag through it.') + f'<div class="a8" data-w><div class="ck8"><b class="num">0</b><span>minutes in</span><div class="gt8" aria-live="polite">{tx}</div></div><div class="ch9">{rows}<div class="ax8">' + ''.join(f'<span style="--a:{t}">{t}</span>' for t in (0, 2, 4, 6, 8, 10, 12)) + '</div><i class="ph8" aria-hidden="true"></i><input type="range" min="0" max="12" step=".1" value="0" aria-label="Minute"></div></div>', fx)

# ---- wallet: the same ad on three steps, the price belongs to the format
def stair8(s, fx):
    B = [('Native', f'{R}22.25 a thousand', ['223', '2,225', '22,250'], 'In the feed', '1.91:1', 'a_native'), ('Popunder', f'{R}19.50 a thousand', ['195', '1,950', '19,500'], 'Behind the window', 'A page', 'a_pop'), ('Social bar', f'{R}18.00 a thousand', ['180', '1,800', '18,000'], 'On the page', 'Floating', 'a_social')]
    who = ''.join(f'<button type="button" {press(i == 0)} data-p="{"|".join(b[2])}" data-f="{b[5]}"><b>{b[0]}</b><span>{b[1]}</span><dl><div><dt>Where</dt><dd>{b[3]}</dd></div><div><dt>Size</dt><dd>{b[4]}</dd></div></dl></button>' for i, b in enumerate(B))
    st = ''.join(f'<div class="st8" style="--k:{i}"><div class="bx8">' + O('earnings') * (i + 1) + f'</div><div class="fc8"><b class="num">{R}{B[0][2][i]}</b><span>{n} impressions</span></div></div>' for i, n in enumerate(('10,000', '1 lakh', '10 lakh')))
    return sec8('stair', s, 'What it buys', hd7('Three steps, three formats.', 'What the wallet pays for ten thousand impressions, a lakh, or ten. Choose a format.') + f'<div class="a8" data-w><div class="wh8" role="group" aria-label="Format">{who}</div><div class="ss8"><div class="ds8"><span class="rk9" aria-hidden="true"><i></i><i></i></span>{G("a_native", "The ad")}</div>{st}</div></div>', fx)

# ---- wallet: the plan is counted out in notes
def close8(s, fx):
    N = [('10,000', 10000, 4), ('5,000', 5000, 1), ('1,000', 1000, 4), ('500', 500, 1), ('100', 100, 3)]; PAY = [('Native', 24000), ('Display', 14000), ('Push', 7000), ('Kept back', 5000)]
    dr = ''.join(f'<div class="nt8" data-v="{v}" data-c="{c}" style="--k:{i}"><div class="bn8" aria-hidden="true"><i></i><i></i><i>{R}{n}</i></div><p><button type="button" aria-label="{n} rupees less">-</button><b class="num">{c}</b><button type="button" aria-label="{n} rupees more">+</button></p></div>' for i, (n, v, c) in enumerate(N))
    bar = ''.join(f'<span style="flex:{v} 1 0"><b>{n}</b><em class="num">{R}{v:,}</em></span>' for n, v in PAY)
    return sec8('close', s, 'Fund the plan', hd7('Count it out before you start.', 'The plan says what the launch needs. Add to the wallet until they match.') + f'<div class="a8" data-w><div class="tp8"><p><b class="num">{R}50,000</b>Store opening, two cities, fourteen days</p><div class="py8">{bar}</div></div><div class="dw8">{dr}</div><div class="cn8" aria-live="polite"><p>The plan<b class="num">{R}50,000</b></p><p>In the wallet<b class="num ct8">{R}49,800</b></p><p class="df8">Difference<b class="num">- {R}200</b></p><button type="button" class="btn" disabled>Fund and send</button></div></div>', fx)

# ---- pre-flight: two versions on a balance
def exch8(s, fx):
    L = [('a_serum', 'A calmer headline', 66), ('a_landing', 'The page itself', 74), ('a_story', 'Another picture', 88), ('a_native', 'The same again', 81)]
    ch = ''.join(f'<button type="button" {press(i == 0)} data-v="{v}" data-f="{f}" data-n="{n}">{G(f)}<span><b>{n}</b>{v / 100:.2f}% click rate</span></button>' for i, (f, n, v) in enumerate(L))
    return sec8('exch', s, 'A or B', hd7('Put A and B on the scales.', 'After a few thousand views, the click rate settles the argument. Choose what B changes.') + f'<div class="a8" data-w><div class="ch8" role="group" aria-label="What B changes">{ch}</div><div class="bal8"><div class="bm8"><i class="ar8"></i><div class="pn8 l">{G("a_native", "Variant A")}<p><b>Variant A</b>0.81% click rate</p></div><div class="pn8 r">{G("a_serum")}<p><b>Variant B</b><span>0.66% click rate</span></p></div></div><i class="po8"></i></div><div class="du8" aria-live="polite"><span>A is ahead by</span><b class="num">0.15</b><button type="button" class="btn">Keep variant A</button><ul><li>A carries the rest of the budget</li><li>B rests, with its numbers saved</li><li>The report shows both</li></ul></div></div>', fx)

# ---- pre-flight: one slip, three readers
def rcpt8(s, fx):
    L = [('Variant A, size', 'Fits'), ('Variant A, format', 'Right'), ('Variant A, policy', 'Clear'), ('Variant B, size', '320 x 250'), ('Variant B, format', 'Right'), ('Variant B, policy', 'Clear')]
    W = [('You', 'See what to fix, and that nothing has been spent.', 'a', 'Fix the size and press test again.'), ('The reviewer', 'Starts with the checks already done and reads the words.', 'b', 'That is what keeps the answer quick.'), ('The publisher', 'Knows the ad fits the slot before it arrives.', 'c', 'No cut-off logos on their page.')]
    who = ''.join(f'<button type="button" {press(i == 0)} data-k="{k}"><b>{a}</b><span>{b}</span><small>{c}</small></button>' for i, (a, b, k, c) in enumerate(W))
    r = '<div class="rp8" data-k="a"><p class="hd8"><b>Pre-flight</b><span class="c">RV-1042</span></p>' + ''.join(f'<p class="b"><span>{n}</span><span class="num">{p}</span></p>' for n, p in L) + f'<p class="b cnt"><span>Landing page</span><b>Opens</b></p><p class="a tt8"><span>Passed</span><b class="num">7 of 8</b></p><p class="c"><span>Slot</span><span>300 x 250</span></p><p class="c"><span>Shown on</span><span>Phone, desktop</span></p><p class="a"><span>To fix</span><b>20 px too wide</b></p><p class="a"><span>Spent so far</span><b>{R}0</b></p><i class="bc9" aria-hidden="true"></i></div>'
    return sec8('rcpt', s, 'The slip', hd7('One slip, three readers.', 'Everybody looks at the same result and finds their own lines.') + f'<div class="a8" data-w><div class="wr8" role="group" aria-label="Who reads it">{who}</div><div class="rs8">{r}</div></div>', fx)

# ---- targeting: the radius as rings round the shop
def rings8(s, fx):
    P = [('Bandra', 292, 4), ('Juhu', 322, 7), ('Dadar', 128, 10), ('Andheri', 18, 12), ('Powai', 72, 17), ('Colaba', 200, 22)]
    pts = ''.join(f'<li data-m="{m}" style="--t:{t}deg"><b>{n}</b><span class="num"></span></li>' for n, t, m in P)
    return sec8('rings', s, 'The radius', hd7('Draw the line where people turn back.', 'A coffee is worth ten minutes. A wedding dress is worth an hour. Set the circle to match.') + '<div class="a8" data-w><div class="rc8"><div><h3>What you offer</h3>' + seg(['A coffee', 'A big purchase'], 'What you offer', 'wx8') + '</div><div><h3>How they travel</h3>' + seg(['On foot or scooter', 'By car or train'], 'How they travel', 'rd8') + '</div><p class="rt8" aria-live="polite"><b class="num">2 of 6</b><span>places inside the circle</span></p>' + rows7([('Radius to set', '<span class="km8">8 km</span>'), ('Views a day, in Mumbai', '1,917'), ('Taps a day', '14')]) + f'</div><div class="rg8"><i style="--r:8"><em>8 km</em></i><i style="--r:16"><em>16 km</em></i><i style="--r:25"><em>25 km</em></i><i class="ok8"></i><ul>{pts}</ul><span class="hm8">{O("targeting")}</span></div></div>', fx)

# ---- campaign posting: put the set together
def look8(s, fx):
    C = [('In the feed', [('a_native', 'Native', 1500, 'Serum, 1.91:1'), ('a_cafe', 'Native', 1500, 'New shop, 1.91:1')]), ('Beside the story', [('a_display', 'Display', 900, 'Box, 300 x 250'), ('a_wrong', 'Not yet', 0, 'Image too wide'), ('a_pop', 'Popunder', 750, 'A page behind')]), ('On a phone', [('a_story', 'Story', 1100, 'Full screen, 9:16'), ('a_grocer', 'Poster', 800, 'In the feed, 3:4')])]
    cols = ''.join(f'<div class="lk8"><h3>{h}</h3><div class="im8">' + ''.join(f'<figure data-p="{p}"{"" if j == 0 else " hidden"}>{G(f, n)}<figcaption><b>{n}</b>{w}{"" if not p else f", {R}{p:,} a day"}</figcaption></figure>' for j, (f, n, p, w) in enumerate(L)) + '</div><p><button type="button" data-d="-1" aria-label="Previous">&lsaquo;</button><button type="button" data-d="1" aria-label="Next">&rsaquo;</button></p></div>' for h, L in C)
    return sec8('look', s, 'Build the set', hd7('Three places, one campaign.', 'Turn through the ads for each place. The daily budget adds itself up.') + f'<div class="a8" data-w>{cols}<div class="nt9"><span class="av8">CR</span><h3>Store opening</h3>{rows7([("Cities", "Two"), ("Radius", "25 km"), ("Runs", "14 days"), ("Goal", "Visits")])}<p class="to8">Each day<b class="num">{R}3,500</b></p><button type="button" class="btn">Send to pre-flight</button></div></div>', fx)

# ---- statistics: every slot, every part of the day
def matrix8(s, fx):
    Z = ['Morning', 'Midday', 'Evening', 'Night']; T = [('Header', 'Banner', [16, 14, 20, 8]), ('In the feed', 'Native', [28, 25, 52, 16]), ('Social bar', 'Floating', [6, 7, 17, 5]), ('All slots', 'Together', [50, 46, 89, 29])]
    head = '<span></span>' + ''.join(f'<button type="button" {press(z == "Evening")} data-i="{i}">{z}</button>' for i, z in enumerate(Z))
    rows = ''.join(f'<p><b>{n}</b>{d}</p>' + ''.join(f'<i data-r="{r}" data-c="{c}" data-v="{v}" style="--q:{min(1, v / 60):.2f}"><b class="num">{v}</b></i>' for c, v in enumerate(L)) for r, (n, d, L) in enumerate(T))
    return sec8('matrix', s, 'Slots and hours', hd7('When do your readers tap?', '214 clicks, sorted by slot and by the time of day. Press a column.') + f'<div class="a8" data-w><div class="mx8" data-w8="">{head}{rows}</div><div class="an8" aria-live="polite">{G("a_native", "A native ad")}<div><h3>The best slot, <span>Evening</span></h3><p class="fr8">Most taps <b>In the feed</b></p><p class="dy8"><b>52 taps</b><span>of 89 in those hours</span></p><ul><li>The feed is where people read slowly, so it is where they tap.</li><li>The header is seen first and passed first. It is worth keeping for its views.</li><li>Small numbers move a lot. Look at a month before you change a page.</li></ul></div></div></div>', fx)

# ---- conversions: seventy-two marks
CURS = '<svg viewBox="0 0 24 36"><path d="M4 3l16 17-7.500.600L17 31l-3.800 1.700-4.300-10.500L4 27z"/></svg>'
def waffle8(s, fx):
    return sec8('waffle', s, 'What became of them', hd7('432 taps. What became of them?', 'Each mark is six taps. Follow them to the page, then to the order.') + '<div class="a8" data-w>' + seg(['<b class="num">432</b> tapped the ad', '<b class="num">396</b> stayed for the page', '<b class="num">18</b> placed an order'], 'Step', 'wf8') + '<div class="wg8" data-at="72" aria-hidden="true">' + CURS * 72 + '</div><div class="wn8"><h3>Who they were</h3><ul>' + ''.join(f'<li style="--p:{n * 10}%"><b>{a}</b><span>{n} orders</span><i></i></li>' for a, n in (('Mumbai', 10), ('Delhi', 8))) + '</ul>' + rows7([('Rate', '4.17%'), ('Cost each', f'{R}72.00'), ('From tap to order', '22 min')]) + '</div></div>', fx)

# ---- placements: the same page, four ways
def win8(s, fx):
    P = [('a_banner', 'Header', '728 x 90'), ('a_native', 'In the feed', '1.91:1'), ('a_display', 'Beside the text', '300 x 250'), ('a_social', 'Social bar', 'Floating'), ('a_video', 'In the story', '16:9'), ('a_push', 'Push', 'Text')]
    T = [('A news home page', 'The last tram line gets a second life', 'City, 4 minutes', '#e6dfd0', 3, 'Many short visits. The top of the page and the feed do the work.'), ('A long story', 'Six months with the people who fix clocks', 'Long read, 18 minutes', '#e3c9ba', 2, 'People stay. One ad between paragraphs is enough, and one beside them.'), ('A community page', 'Who else is up for Sunday?', '214 replies', '#cbd5c8', 2, 'Visitors come back all day. A small floating card suits it.'), ('Mostly phones', 'Where to eat before nine', 'Food, 3 minutes', '#c5d0d7', 3, 'Narrow and quick. Feed first, no side column.')]
    tabs = ''.join(f'<button type="button" {press(i == 0)} data-h="{b}" data-s="{c}" data-c="{d}" data-o="{o}"><b>{a}</b><span>{x}</span></button>' for i, (a, b, c, d, o, x) in enumerate(T)); cards = ''.join(f'<li>{G(f, n)}<b>{n}</b><span class="num">{p}</span></li>' for f, n, p in P)
    return sec8('win', s, 'Plan the page', hd7('Which slots suit this page?', 'Pick a kind of page. The slots that suit it step forward, the others wait.') + f'<div class="a8" data-w><div class="wt8" role="group" aria-label="Kind of page">{tabs}</div><div class="br8"><p class="ba8"><i></i><i></i><i></i><span>dailynews.com</span></p><div class="bh8"><div><h3>{T[0][1]}</h3><p>{T[0][2]}</p><span class="bt8">Read on</span></div>{G("a_display")}</div><ul>{cards}</ul></div></div>', fx)

# ---- live delivery: one open slot as a metro line
def metro8(s, fx):
    ST = [('First', 'A page opens', 'dailynews.com'), ('Then', 'The slot asks', 'Native, Mumbai'), ('Then', 'Campaigns answer', 'Three could'), ('Then', 'The ad appears', 'Store opening'), ('Last', 'Both sides count', 'One impression')]; X = [60, 290, 520, 750, 980]
    svg = '<svg viewBox="0 0 1040 330" preserveAspectRatio="none" aria-hidden="true"><path class="m0" d="M60 150H980"/><path class="d1" d="M290 150C340 150 330 290 390 290H520C690 290 690 150 750 150"/><path class="d2" d="M520 150C556 150 556 214 600 214H670C714 214 714 150 750 150"/><path class="d3" d="M750 150C800 150 790 262 838 262H892C940 262 930 150 980 150"/></svg>'
    st = ''.join(f'<li style="left:{x / 10.4:.2f}%"><p><time>{t}</time><b>{a}</b><span>{b}</span></p><i></i></li>' for x, (t, a, b) in zip(X, ST))
    al = ''.join(f'<p class="al8 l{k}" style="left:{x / 10.4:.2f}%;top:{y / 3.3:.1f}%"><b>{a}</b>{b}</p>' for k, x, y, a, b in ((1, 420, 290, 'Serum launch', 'Same size, budget left'), (2, 635, 214, 'The smaller picture', 'Same campaign'), (3, 865, 262, 'Quiet slot', 'Asks again next time')))
    B = [('A normal page', 'Straight through. The reader sees the ad with the story, and both sides count one.'), ('The day is spent', 'Store opening has used its daily budget. The next campaign that fits takes the slot.'), ('Another size', 'The slot is narrower on this phone. The campaign has a picture for that too.'), ('Nothing fits', 'No approved ad has this shape today. The page stays as it is, with no gap to explain.')]
    return sec8('metro', s, 'The route', hd7('One open slot, stop by stop.', 'It happens while the page is loading. Press a bad day and see where it turns.') + f'<div class="a8" data-w data-l="0"><div class="mt8">{svg}<ol>{st}</ol>{al}<span class="tr8" aria-hidden="true"></span></div><div class="mb8" role="group" aria-label="What happens">' + ''.join(f'<button type="button" {press(i == 0)}><b>{a}</b><span>{b}</span></button>' for i, (a, b) in enumerate(B)) + '</div></div>', fx)

# ---- one belt, four stations: a website getting ready, and a tap becoming an order
CONV = {'websites': ('From an address to the first ad.', 'Four stops, and what the console says at each.', [('Add', 'websites', 'Type the address and choose what it is about.', [('Address', 'finstack.co'), ('About', 'Finance'), ('Pages found', '8')]), ('Verify', 'preflight', 'Paste one tag in the page head. The console goes and looks.', [('Meta tag', 'Found'), ('Address', 'Yours'), ('Tried', 'Twice')]), ('Read', 'campaign-review', 'A person opens the site before any ad does.', [('Pages opened', '5'), ('Policy', 'Clear'), ('Answer', 'Approved')]), ('Place', 'placements', 'Make the first slot and copy its line of code.', [('Slot', 'In the feed'), ('Format', 'Native'), ('Status', 'Serving')])]),
        'conversions': ('From the tap to the count.', 'Four stops, and what is written down at each.', [('Tap', 'live-delivery', 'The ad link carries a click ID with it.', [('Click', 'c-8841'), ('From', 'Native, Mumbai'), ('At', '11:12')]), ('Page', 'websites', 'Your shop keeps the ID while people look around.', [('Landing page', 'Opened'), ('Looked at', '3 things'), ('ID kept', 'Yes')]), ('Order', 'wallet', 'When they buy, your shop calls one link.', [('Event', 'order'), ('Worth', R + '1,240'), ('Sent at', '11:19')]), ('Count', 'conversions', 'The exchange adds one, to the right ad.', [('Conversions', '18'), ('Cost each', R + '72.00'), ('Repeats', 'Skipped')])])}
def conv8(s, fx):
    h, p, C = CONV[s]; st = ''.join(f'<button type="button" {press(i == 0)} style="--k:{i}"><b>{a}</b><span>{t}</span>{rows7(r)}</button>' for i, (a, _, t, r) in enumerate(C))
    return sec8('conv', s, 'Step by step', hd7(h, p) + f'<div class="a8" data-w><div class="cs8">{st}</div><div class="bt8x"><div class="go8" aria-hidden="true">' + ''.join(f'<span{" class=on" if i == 0 else ""}>{O(o)}</span>' for i, (_, o, _, _) in enumerate(C)) + '</div><i class="be8" aria-hidden="true"></i></div></div>', fx)

# ---- reports: the bill as a sum
def sum8(s, fx):
    T = [('', 58240, 0, 'Impressions', 'Times the ad was shown, in two cities over two weeks.'), ('&times;', 22.25, 2, 'Rupees a thousand', 'The rate for this format in this campaign.'), ('&divide;', 1000, 0, 'Because it is a thousand', 'CPM means cost for a thousand impressions.'), ('=', 1295.84, 2, 'Rupees spent', 'The same number in the report, the wallet and the file.')]
    f = lambda v, d: f'{v:,.{d}f}'
    return sec8('sum', s, 'The bill', hd7('A bill you can work out yourself.', 'Three numbers from the report. The fourth is what left the wallet.') + '<div class="a8" data-w>' + ''.join(f'<div class="su8 n{i}" style="--k:{i}"><p class="bg8"><em>{o}</em><b class="num" data-v="{v}" data-d="{d}">{f(v, d)}</b></p><h3>{a}</h3><p>{b}</p></div>' for i, (o, v, d, a, b) in enumerate(T)) + f'<p class="sf8"><span><b>{R}0.00 platform fee</b>shown on its own line</span><span><b>{R}48,704.16 left</b>still in the wallet</span><button type="button" class="btn">Work it out again</button></p></div>', fx)

# ---- ad formats: drag a picture until it fits a slot
def sizes8(s, fx):
    sl = lambda i, l, lo, hi, v: f'<label class="dm8"><span>{l}</span><b class="num"></b><input type="range" min="{lo}" max="{hi}" step="2" value="{v}" data-i="{i}"></label>'
    return sec8('dim', s, 'Size it', hd7('Does your picture fit?', 'Drag the width and the height. The four common shapes are drawn behind it.', 'sz8') + '<div class="a8" data-w><div class="dc8">' + sl(0, 'Width', 120, 760, 320) + sl(1, 'Height', 60, 440, 250) + '<div class="opt6 fit8" role="group" aria-label="Snap to a shape">' + ''.join(f'<button type="button" data-w="{w}" data-h="{h}" aria-pressed="false">{n}</button>' for n, w, h in (('300 x 250', 300, 250), ('728 x 90', 728, 90), ('16:9', 640, 360), ('1.91:1', 600, 314))) + '</div></div><svg class="dv8" viewBox="0 0 800 480" aria-hidden="true"><g class="gh8"></g><rect class="me9" rx="6"/><text class="tl9" text-anchor="middle"></text></svg><div class="dr8" aria-live="polite"><p>Closest slot<b class="near8"></b></p><p>Shape<b class="rat8"></b></p><p class="big8">The tester says<b></b><small></small></p></div></div>', fx)

# ---- tools: switch them on, watch the week get shorter
ENDS = {'campaign-posting': 'Briefs in three apps', 'targeting': 'Ads in the wrong city', 'preflight': 'Broken links, paid for', 'campaign-reports': 'Copying numbers by hand', 'websites': 'Proving the site is yours', 'placements': 'A new code for each ad', 'statistics': 'Guessing which slot works', 'earnings': 'Waiting for a statement', 'campaign-review': 'Ads nobody looked at', 'live-delivery': 'Empty slots', 'wallet': 'A surprise on the card', 'conversions': 'Taps with no ending'}
def pick8(s, fx):
    ON8 = ('campaign-posting', 'preflight', 'wallet')
    g = ''.join(f'<div><h3>{GN[k]}</h3>' + ''.join(f'<button type="button" {press(x in ON8)} data-e="{e(ENDS[x])}">{img(f"art/o_{x}_s.webp")}<span>{e(PR[x][0])}</span></button>' for x in L) + '</div>' for k, L in GRP.items())
    return sec8('pick', s, 'Start with three', hd7('Start with three. Add the next.', 'Three are enough for a first campaign. Switch on more and see what leaves your week.') + f'<div class="a8" data-w><div class="pg8">{g}</div><div class="gn8" aria-live="polite"><p><b class="num">3</b><span>switched on. Gone from your week:</span></p><ul></ul></div></div>', fx, 'steps')

# ---- a list on the left, a sheet on the right: what you paste, and three campaigns to copy
TAG = '<script async src="https://ads.rivinityads.in/tag.js" data-placement="YOUR_PLACEMENT_ID"></script>'
REPO = {'connects': ('What you actually add', ('Everything that touches your site.', 'Two lines of code and two saved details. Nothing else moves.'), ('Your website', 'dailynews.com'), [('The ad tag', 'One line for each slot', 'Paste it where the ad should appear. It loads on its own, after your page has started.', [('Script', 'Async'), ('Needs', 'A placement ID'), ('Goes in', 'The page body')], TAG), ('The ownership tag', 'Once for each site', 'A meta tag in the page head. It shows the site is yours.', [('Type', 'Meta tag'), ('Goes in', 'The page head'), ('How often', 'Once')], '<meta name="rivinityads-site-verification" content="YOUR_CODE" />'), ('The postback link', 'Only if you sell online', 'Your shop calls it after an order. The click ID comes back with it.', [('Carries', 'Click ID, event'), ('Called', 'After an order'), ('Optional', 'Yes')], 'https://tracking.rivinityads.example/postback?click_id={click_id}&event={event}'), ('The way you are paid', 'Saved once', 'Publishers choose UPI or a bank transfer.', [('UPI', 'Your UPI ID'), ('Bank transfer', 'Your account'), ('Change it', 'Any time')], ''), ('The way you pay', 'Saved once', 'Advertisers fund a wallet and campaigns draw from it.', [('At once', 'UPI, card, net banking'), ('By hand', 'Bank transfer'), ('Smallest', R + '500')], ''), ('Taking it out', 'If you ever leave', 'Remove the tag and the page is as it was.', [('Lines to remove', 'One for each slot'), ('Your content', 'Untouched'), ('Your numbers', 'Export them first')], '')]),
        'advertisers': ('Three campaigns', ('Three campaigns, start to next step.', 'What they wanted, how they were set up, what the tester said.'), ('Example campaigns', 'All three are illustrative'), [('A store opening', 'Two cities', 'A retailer opens in Delhi and Mumbai and wants people nearby to know in the first two weeks.', [('Setup', '25 km, native and display'), ('Budget', R + '50,000'), ('Pre-flight', '2 of 3 variants ready'), ('Next', 'Send the two that passed')], ''), ('A new serum', 'Three regions', 'A skincare brand launches a vitamin C serum. One native ad and one display box.', [('Setup', 'By country and region'), ('Pre-flight', '7 of 8 checks passed'), ('To fix', 'The size of one image'), ('Next', 'Resize, test, send')], ''), ('A free trial', 'Three cities', 'An invoicing app wants small businesses to start a trial.', [('Setup', 'Push and social bar'), ('Counted', 'Sign-ups'), ('Pre-flight', '8 of 8 checks passed'), ('Next', 'Sign-ups beside the clicks')], ''), ('Yours', 'Start here', 'Write one sentence and the builder makes the first draft.', [('Takes', 'A few minutes'), ('Costs', 'Nothing until it runs'), ('Then', 'Four checks and a person')], '')])}
def repo8(s, fx):
    nm, (h, p), (o1, o2), F = REPO[s]
    li = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}"><b>{f[0]}</b><span>{f[1]}</span></button>' for i, f in enumerate(F)); cp = lambda c: f'<div class="cod8"><code>{e(c)}</code><button type="button" class="btn cp8">Copy</button></div>' if c else ''
    pg = ''.join(f'<article{"" if i == 0 else " hidden"}><h3>{a}</h3><p>{c}</p>{cp(x)}{rows7(r)}</article>' for i, (a, _, c, r, x) in enumerate(F))
    return sec8('repo', s, nm, hd7(h, p) + f'<div class="a8" data-w><p class="tb8"><b>{o1}</b><span>{o2}</span></p><div class="fl8" role="tablist" aria-label="{nm}">{li}</div><div class="pg9">{pg}</div></div>', fx)

# ---- publishers: paste the line, the slot fills
def tag9(s, fx):
    ln = lambda n, t, c='': f'<p class="{c}"><i>{n}</i><code>{t}</code></p>'; q = lambda t: e(t)
    code = ln(12, q('<article class="story">')) + ln(13, '  ' + q('<h1>The last tram line</h1>')) + ln(14, '  ' + q('<p>It opens again in spring.</p>')) + ln(15, '  ' + q('<script async src="https://ads.rivinityads.in/tag.js"') + '<br>   ' + q('data-placement="pl-2042"></script>'), 'nw9') + ln(16, '  ' + q('<p>The first drivers were</p>')) + ln(17, q('</article>'))
    return sec8('tag', s, 'One line', hd7('One line on your page.', 'Paste it where the ad should stand. The slot keeps its room, and the story goes on around it.') + f'<div class="a8" data-w data-on="0"><div class="ed9"><p class="eh9"><b>story.html</b><span>dailynews.com</span></p>{code}<div class="eb9"><button type="button" class="btn pst9">Paste the line</button><button type="button" class="btn q cp8" data-c="{e(TAG)}">Copy the tag</button></div></div><div class="pv9"><p class="eh9"><b>What readers see</b></p><div class="pp9"><h3>The last tram line gets a second life</h3><p>It opens again in spring, with four stops and one very patient driver.</p><div class="sl9">{img("media/a_native.webp", "A native ad in the story")}</div><p>The first drivers were hired from the same street the line runs through. Most of them still live there.</p></div></div></div>', fx)

# ---- contact: four messages
def thread8(s, fx):
    M_ = [('You', 'What happened, in a line or two', 'The clipboard above writes the first version. Add the campaign number or the slot if you have it.', [('About', 'Campaign setup'), ('Campaign', 'RV-1042'), ('In short', 'It is paused')]), ('Support', 'We open the same page', 'A person looks at the campaign, the slot or the payout you mean, not at a script.', [('Opened', 'Store opening'), ('Found', 'End date was yesterday'), ('Written by', 'A person')]), ('Support', 'You get an answer you can use', 'What it was, what to press, and a link to the right place in the console.', [('Reason', 'The run ended'), ('To do', 'Choose a new end date'), ('Where', 'Campaigns, Store opening')]), ('You', 'It stays in one thread', 'Everything is kept under the ticket, so nobody asks you the same thing twice.', [('Status', 'Resolved'), ('Kept in', 'Support'), ('Open again', 'Any time')])]
    x = ''.join(f'<article class="{"on" if i == 0 else ""}"><button type="button" aria-expanded="{"true" if i == 0 else "false"}"><i aria-hidden="true">{a[0]}</i><b>{h}</b><span>{a}</span></button><div><div><p>{t}</p>{rows7(r)}</div></div></article>' for i, (a, h, t, r) in enumerate(M_))
    return sec8('thread', s, 'What happens next', hd7('Four short messages, then it is solved.', 'No bot, no queue number. One ticket from the first line to the last.') + f'<div class="a8" data-w>{x}</div>', fx)

# ---- consoles: who works where
def roles8(s, fx):
    RO = [('Brands and shops', 'Post campaigns, fund them and read the results.', 'at'), ('Agencies', 'Several clients, one wallet, a report for each.', 'at'), ('Site owners', 'Add sites, make slots, follow the earnings.', 'p'), ('Designers', 'Preview, test and fix before anything is sent.', 't'), ('The exchange team', 'Read campaigns and sites, answer tickets.', 'dt')]
    PL = [('a', 'Advertiser', 'cs_advertiser', 'Buy and measure', 'Overview, campaigns, audiences, billing'), ('p', 'Publisher', 'cs_publisher', 'Place and earn', 'Websites, placements, statistics, payments'), ('d', 'Admin', 'cs_admin', 'Review and run', 'Queue, people, tickets, settings'), ('t', 'Ad tester', 'cs_tester', 'Preview and check', 'Two variants, five previews, four checks')]
    return sec8('roles', s, 'Who uses them', hd7('Who sits where.', 'Four consoles, five kinds of people. Pick one and see where they work.') + '<div class="a8" data-w><div class="ro8" role="group" aria-label="Role">' + ''.join(f'<button type="button" {press(i == 0)} data-in="{w}"><b>{a}</b><span>{b}</span></button>' for i, (a, b, w) in enumerate(RO)) + '</div><div class="pf9">' + ''.join(f'<a href="{CASE_APP[i]}" data-k="{k}" class="{"no" if k not in "at" else ""}"><span class="sh8"><img src="media/{f}_s.webp" alt="{n} console" loading="lazy" decoding="async"></span><b>{n}</b><span>{a}</span><small>{b}</small></a>' for (k, n, f, a, b), i in zip(PL, CASE_APP)) + '</div></div>', fx)

OWN = {'flow': flow8, 'board': board8, 'stair': stair8, 'cal': cal8, 'exch': exch8, 'close': close8, 'gantt': gantt8, 'rings': rings8, 'look': look8, 'matrix': matrix8, 'waffle': waffle8, 'win': win8, 'rcpt': rcpt8, 'metro': metro8, 'conv': conv8, 'sum': sum8, 'sizes': sizes8, 'pick': pick8, 'repo': repo8, 'tag': tag9, 'thread': thread8, 'roles': roles8}
KIND7.update({k: (lambda f: lambda s, i, fx: f(s, fx))(f) for k, f in OWN.items()})
KIND7.update({'deck': deck9, 'lines': lines9, 'tiles': tiles9, 'roll': roll9, 'rule': rule9, 'ruler': ruler9, 'band': band9, 'nxt': nxt, 'street': lambda s, i, fx: next8(s), 'dev': lambda s, i, fx: dev(s, i, fx, one_ui), 'tour': lambda s, i, fx: tour9(s, one_ui, fx)})
def room9(s, i, fx):
    n, g, line, h, lead, *_ = PR[s]; return fxd(scene('x9-room dev g-' + g, px('s_desks_all', f'{n} running on a large screen on a desk') + f'<div class="scr" style="{pc(SPOT)}">{one_ui(s)}</div>', said(e(h), '', e(lead), '<dl class="nt9r">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in DEV[s][:3]) + '</dl>'), '', 'screen', 'data-n="The screen"'), fx)
KIND7['room'] = room9
