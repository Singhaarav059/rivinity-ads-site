# python3 site/pages.py -> public/site/*.html and the sheets and scripts beside them: the homepage, twelve tools and ten more pages, all from the same scenes
import sys; sys.dont_write_bytecode = True
from own import *
from collections import Counter
USE = Counter(); WHO = {}
def go7(s, *L):                                          # the scenes of a page after its first one, each with the way it arrives
    for k, _ in L: USE[k] += 1; WHO.setdefault(k, []).append(s)
    return [KIND7[k](s, i, fx) for i, (k, fx) in enumerate(L)]
def join(L):
    """the button on the first screen leads to #screen: the tool's own screen, or the scene that shows it best"""
    x = ''.join(L)
    if 'id="screen"' in x or 'id=screen' in x: return x
    for a, b in (('id="stp"', 'id="screen"'), ('id="lay"', 'id="screen"'), ('<section class="sc x7 x8 x8-matrix"', '<section id="screen" class="sc x7 x8 x8-matrix"'), ('<section class="sc x7 x8 x8-conv"', '<section id="screen" class="sc x7 x8 x8-conv"')):
        if a in x: return x.replace(a, b, 1)
    return x
assets()
write('index.html', 'RivinityADS: the ad exchange for advertisers and publishers', 'Launch campaigns you can test first, or fill the ad slots on your own site. Twelve tools and three consoles on one exchange.', body(), home=True)
TOOL = {
 'campaign-posting': (('day', 'swing'), ('tour', 'lift'), ('look', 'pin'), ('ben', 'blind'), ('tiles', 'pan'), ('wir', 'turf')),
 'targeting': (('rings', 'map'), ('ruler', 'turf'), ('room', 'lid'), ('ben', 'wipe'), ('lines', 'swing'), ('band', 'pan')),
 'preflight': (('tri', 'pan'), ('cmp', 'wipe'), ('exch', 'feed'), ('rcpt', 'lift'), ('tour', 'lid'), ('cht', 'turf'), ('nxt', 'blind')),
 'campaign-reports': (('lay', 'drawer'), ('sum', 'pin'), ('rul', 'pan'), ('ben', 'sheets'), ('roll', 'lift'), ('band', 'blind')),
 'websites': (('conv', 'shutter'), ('ben', 'sheets'), ('room', 'lid'), ('roll', 'feed'), ('nxt', 'wipe')),
 'placements': (('ben', 'sheets'), ('win', 'pan'), ('stp', 'swing'), ('rul', 'feed'), ('crd', 'blind'), ('wir', 'lift')),
 'statistics': (('cmp', 'doors'), ('matrix', 'blind'), ('rule', 'wipe'), ('crd', 'lift'), ('band', 'sheets')),
 'earnings': (('flow', 'map'), ('dev', 'lid'), ('cal', 'swing'), ('ben', 'sheets'), ('deck', 'wipe'), ('street', '')),
 'campaign-review': (('gantt', 'wipe'), ('rul', 'lift'), ('tri', 'blind'), ('board', 'drawer'), ('tour', 'night'), ('cht', 'turf'), ('nxt', 'pan')),
 'live-delivery': (('dev', 'lid'), ('wir', 'turf'), ('metro', 'pan'), ('rule', 'swing'), ('ben', 'pin'), ('acc', 'blind')),
 'wallet': (('stair', 'drawer'), ('dev', 'lid'), ('close', 'feed'), ('ben', 'sheets'), ('lines', 'pin'), ('street', '')),
 'conversions': (('waffle', 'map'), ('conv', 'pan'), ('rule', 'lift'), ('ben', 'drawer'), ('tiles', 'wipe'), ('street', '')),
}
HX['admin2'] = ('One console for all twelve.', 'Pick a tool, the screen follows.', '')
def client(k):
    L, Ph = (.3601, .1581, .5126, .5714), (.846, .4478, .115, .4438); s, nm, d, a, b, f = CASES[k]
    pic = px('s_desks_' + {'advertiser': 'adv', 'publisher': 'pub', 'admin': 'adm', 'ad-tester': 'tst'}[s], '', 'rm on') + f'<div class="wk on"><div class="lp" style="{pc(L)};background:#f7f4ec;--cb:{max(8, 100 - 159.5 / (size(f"media/{a}.webp")[0] / size(f"media/{a}.webp")[1])):.2f}%"><div class="brw"><i></i><i></i><i></i><span>{e(nm)}</span></div>{img(f"media/{a}.webp", nm + " console on a laptop")}</div><div class="phs" style="{pc(Ph)}">{img(f"media/{b}.webp", nm + " console on a phone")}</div></div>'
    dl = f'<dl class="fe"><div><dt>For</dt><dd>{e(WX[s][0])}</dd></div><div><dt>Inside</dt><dd>{e(WX[s][1])}</dd></div><div><dt>Sample</dt><dd>{e(WX[s][2])}</dd></div>' + ''.join(f'<div><dt>{e(x)}</dt><dd>{e(y)}</dd></div>' for x, y in f) + f'</dl><p class="cta"><a class="btn" href="{CASE_APP[s]}">Open the console</a></p>'
    return scene('wrk one', pic, said(e(nm) + '.', KIND[s] + '.', '', dl), '', s, f'data-n="{e(nm)}"')
def every():
    G_ = [g for g, (_, n, _) in enumerate(GM) for _ in range(n)]
    return scene('lst', px('panel', ''), said('All twenty-six, one line each.'), '<div class="grp3 four4" data-w>' + ''.join(f'<div class="card"><h3>{t}</h3><ul>' + ''.join(f'<li><b>{e(SHORT[m[0]])}</b><span>{e(ONE[m[0]])}</span></li>' for k, m in enumerate(M) if G_[k] == g) + '</ul></div>' for g, (t, n, d) in enumerate(GM)) + '</div>', 'every')
HX['p.features'] = ('Open a drawer.', 'See how each one works.', 'What it is, what it ends and a small example.'); HX['p.models'] = ('Watch the ad and the money.', 'They travel the same road.', '')
def build(only=None):
    P = {s + '.html': lambda s=s: (f'{PR[s][0]} | RivinityADS', PR[s][4], hero6(s) + join(go7(s, *TOOL[s]))) for s in PR}
    P['tools.html'] = lambda: ('Twelve tools | RivinityADS', 'Every RivinityADS tool in one place: four for advertisers, four for publishers and four that connect them.', (lambda x: tools1() + inside('admin2').replace('id=inside', 'id=admin') + x[0] + film('road', 'They read the same numbers.', 'So nobody retypes them.', '', [('One campaign', 'What you write in the brief is what the tester, the reviewer and the slot all see.'), ('One impression', 'Counted once, shown to the advertiser and to the publisher.'), ('One wallet', 'Every campaign draws from it, every draw is listed.')], 'shared') + x[1])(go7('tools', ('pick', 'wipe'), ('tiles', 'pan'))))
    P['advertisers.html'] = lambda: ('Advertisers | RivinityADS', 'Plan, test and launch campaigns by city, region or radius, and follow every rupee.', (lambda x: trades1() + fxd(five1(), 'blind') + x[0] + x[1] + film('visit', 'What a good ad brings in.', 'Somebody through the door.', '', [('It is nearby', 'The radius ends where people stop travelling.'), ('It is today', 'The hours and the dates are yours to set.'), ('It is counted', 'The tap, the visit and the order are in one report.')], 'result') + x[2])(go7('advertisers', ('stp', 'swing'), ('repo', 'sheets'), ('lines', 'wipe'))))
    P['publishers.html'] = lambda: ('Publishers | RivinityADS', 'Add your website, paste one tag, choose your slots and follow what each one earns.', (lambda x: pub1() + x[0] + lawn1('p.models') + x[1] + x[2])(go7('publishers', ('tag', 'pan'), ('tri', 'wipe'), ('crd', 'blind'))))
    P['ad-formats.html'] = lambda: ('Ad formats | RivinityADS', 'Banner, native, display, video, push, social bar and popunder, shown on a page at their real shapes.', (lambda x: formats1() + fxd(seven1(), 'blind') + x[0] + x[1] + x[2])(go7('ad-formats', ('sizes', 'pan'), ('lay', 'map'), ('roll', 'lift'))))
    P['consoles.html'] = lambda: ('Consoles | RivinityADS', 'The advertiser, publisher and admin consoles and the ad tester, with sample records inside.', (lambda x: work6() + ''.join(fxd(client(k), 'pan') for k in range(4)) + x[0] + x[1] + x[2])(go7('consoles', ('stp', 'swing'), ('roles', 'feed'), ('acc', 'turf'))))
    P['features.html'] = lambda: ('Features | RivinityADS', 'The twenty-six parts of the exchange: tags, formats, checks, targeting, tracking and payments.', (lambda x: feat1() + stock1('p.features') + fxd(every(), 'pan') + x[0])(go7('features', ('acc', 'pin'))))
    P['live-board.html'] = lambda: ('Live board | RivinityADS', 'Every slot, the campaign it carries and where it runs, on one board.', (lambda x: board6() + x[0] + fxd(trays1(), 'pan') + x[1] + x[2])(go7('live-board', ('day', 'doors'), ('ben', 'blind'), ('cht', 'wipe'))))
    P['connects.html'] = lambda: ('How it connects | RivinityADS', 'Keep your website, creatives, tracking and payments. One tag and one link connect them.', (lambda x: conn1() + fxd(two1(), 'pan') + x[0] + film('same', 'What does not change.', 'The work you already do.', '', [('Your pages', 'Same address, same system, same words.'), ('Your shop', 'Same orders, same payment company, same boxes.'), ('Your people', 'Nothing new to learn before Monday.')], 'same') + x[1])(go7('connects', ('repo', 'swing'), ('deck', 'lift'))))
    P['about.html'] = lambda: ('About | RivinityADS', 'An ad exchange built by Prakhar: test before you spend, a person reads every campaign, both sides see one number.', (lambda x: about1() + x[0] + fxd(film('road', 'From an idea to a visit.', 'That is the whole job.', '', [('For the shop', 'One console to fund, target, test and launch.'), ('For the site', 'Slots that are checked, and pay for what they show.'), ('For the reader', 'An ad that fits the page and says what it is.')], 'for', more='<div class="cta"><a class="btn" href="consoles.html">See the consoles</a></div>'), 'pan') + fxd(work1(), 'sheets') + x[1])(go7('about', ('ben', 'pin'), ('deck', 'lift'))))
    P['contact.html'] = lambda: ('Contact | RivinityADS', 'Ask about a campaign, a placement or a payout. Your answers write the ticket.', contact1() + ''.join(go7('contact', ('thread', 'letter'), ('lay', 'map'))))
    for f, fn in P.items():
        if only and f[:-5] not in only: continue
        write(f, *fn())
build(sys.argv[1:])
F = glob.glob(D + '/site/*.html'); T_ = {f: rd(f) for f in F}; print(len(F), 'pages | em dashes', sum(t.count('\u2014') for t in T_.values()), '| old names', sorted({w for t in T_.values() for w in re.findall(r'(?i)decommerce|demaze|northfold|krupal|linen dress|navy tee|aditi', t)}), '| layouts over three pages', {k: v for k, v in WHO.items() if len(v) > 3})
have = {os.path.basename(f)[:-5] for f in F}
for f, t in T_.items():
    lost = {h for h in re.findall(r'href="#([\w-]+)"', t)} - set(re.findall(r'\sid="?([\w-]+)', t)) - {'top'}
    if lost: print('NO SUCH PLACE', os.path.basename(f), sorted(lost))
    for p in set(re.findall(r'(?:src|href)="((?:art|media)/[^"?]+)"', t)) | set(re.findall(r'url\(((?:art|media)/[^)]+)\)', t)):
        if not os.path.exists(f'{D}/{p}'): print('NO PICTURE', os.path.basename(f), p)
