# python3 art.py [names]   finished renders (studio/out) -> ../public/art in three sizes with the template's muted grade, the strips behind the bar, the object pictures, the cut pieces; and the few pictures that needed our name
import json, os, sys, glob
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); O = H + '/studio/out/'; A = os.path.normpath(H + '/../public/art') + '/'; MD = os.path.normpath(H + '/../public/media') + '/'; PL = H + '/data/places/'
def grade(im, sat=.94, lift=0., warm=.4):
    a = np.asarray(im.convert('RGBA')).astype(np.float32); c = a[..., :3]; y = (c[..., 0] * .299 + c[..., 1] * .587 + c[..., 2] * .114)[..., None]; c = y + (c - y) * sat; c = c * (1 - lift) + 236 * lift; c += np.array([3, 1, -3], np.float32) * warm; a[..., :3] = c.clip(0, 255); return Image.fromarray(a.round().astype(np.uint8))
def three(n, im, q=82):
    im = im.convert('RGB'); im.save(A + n + '.webp', quality=q, method=4); [im.resize((w, round(im.size[1] * w / im.size[0])), Image.LANCZOS).save(A + n + s + '.webp', quality=q, method=4) for w, s in ((1600, '_m'), (900, '_s'))]
def cap(n, m):
    h = 132; a = np.asarray(m.convert('RGB').crop((0, 0, 2688, h))).astype(np.float32)[::-1]; s = np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))).astype(np.float32); k = np.linspace(1, 0, h)[:, None, None] ** .7; Image.fromarray((s * k + a * (1 - k)).clip(0, 255).astype(np.uint8)).resize((1344, 66), Image.LANCZOS).save(A + f'cap_{n}.webp', quality=84, method=4)
def trim(m, t=6): return m.crop(m.getchannel('A').point(lambda v: 255 if v > t else 0).getbbox())
NEW = {'bareads_quick-commerce': 's_bare_quick-commerce', 'bareads_self-checkout': 's_bare_self-checkout', 'bareads_models': 's_bare_models', 'layads_campaign-reports': 's_lay_campaign-reports', 'layads_ad-formats': 's_lay_ad-formats', 'layads_advertisers': 's_lay_advertisers', 'layads_contact': 's_lay_contact'}
new = lambda out, *src: not os.path.exists(out) or os.path.getmtime(out) < max(os.path.getmtime(s) for s in src)
def one(f):
    n = os.path.basename(f)[:-4]
    if '_cut' in n: return
    with Image.open(f) as m:
        if m.size[0] < (1000 if n.startswith('icon_') else 2688): return                          # a draft
        s = 'o_' + n[5:] if n.startswith('icon_') else 'x_' + NEW.get(n, 's_' + n)
        if not new(A + s + '.webp', f): return
        m = grade(m, .92, .02, .5) if n.startswith('icon_') else grade(m)
    if n.startswith('icon_'):
        b = trim(m.crop((40, 0, 960, 562)), 120); w, h = b.size; k = max(w / 640, h / 440); b = b.resize((round(w / k), round(h / k)), Image.LANCZOS); c = Image.new('RGBA', (760, 475)); c.paste(b, ((760 - b.size[0]) // 2, 462 - b.size[1])); c.resize((380, 237), Image.LANCZOS).save(A + s + '_s.webp', quality=88, method=4); c.save(A + s + '.webp', quality=88, method=4)
    else: J = json.load(open(O + n + '.json')); J and json.dump(J, open(PL + n + '.json', 'w')); cap(s[2:], m); three(s, m)
    return n
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as X: done = [n for n in X.map(one, sorted(glob.glob(O + '*.png'))) if n]
only = False
P = json.load(open(H + '/data/cuts.json'))
f = O + 'endless-aisle_cut.png'
if os.path.exists(f) and Image.open(f).size[0] == 2688 and new(A + 's_piles.webp', f):
    m = grade(Image.open(f)); J = json.load(open(O + 'endless-aisle.json')); B = []
    for i in range(12):
        x, y, w, h = J[f'c{i}']; q = tuple(round(v) for v in (x * 2688, y * 1512, (x + w) * 2688, (y + h) * 1512)); c = m.crop(q); b = c.getchannel('A').point(lambda v: 255 if v > 30 else 0).getbbox(); B.append((q[0] + b[0], q[1] + b[1], q[0] + b[2], q[1] + b[3]))
    W, HH = max(b[2] - b[0] for b in B), max(b[3] - b[1] for b in B); S = Image.new('RGBA', (W * 4, HH * 3)); P['pile'] = []
    for i, b in enumerate(B): cx = (b[0] + b[2]) // 2; q = (cx - W // 2, b[3] - HH, cx - W // 2 + W, b[3]); S.paste(m.crop(q), ((i % 4) * W, (i // 4) * HH)); P['pile'].append([q[0] / 2688, q[1] / 1512, W / 2688, HH / 1512])
    S.save(A + 's_piles.webp', quality=86, method=4); done.append('piles')
if os.path.exists(O + 'self-checkout_cut5.png') and Image.open(O + 'self-checkout_cut5.png').size[0] == 2688 and new(A + 's_sc5.webp', O + 'self-checkout_cut5.png'):
    P['sc'] = []
    for i in range(6): m = grade(Image.open(O + f'self-checkout_cut{i}.png')); b = m.getchannel('A').point(lambda v: 255 if v > 10 else 0).getbbox(); m.crop(b).save(A + f's_sc{i}.webp', quality=88, method=4); P['sc'].append([b[0] / 2688, b[1] / 1512, (b[2] - b[0]) / 2688, (b[3] - b[1]) / 1512])
    done.append('basket')
json.dump(P, open(H + '/data/cuts.json', 'w'))
# the printer's nameplate: the panel is filled from its own clean part, then lettered in our type
src = H + '/data/printer.webp'
if not os.path.exists(src): Image.open(A + 'printer.webp').save(src, lossless=True)
m = Image.open(src).convert('RGBA'); a = np.asarray(m).copy(); a[408:470, 204:576] = np.asarray(Image.fromarray(a[408:470, 600:940]).resize((372, 62), Image.BICUBIC)); m = Image.fromarray(a)
F = ImageFont.truetype(H + '/data/bricolage.ttf', 47); F.set_variation_by_axes([600] if len(F.get_variation_axes()) == 1 else [ax['default'] if ax['name'] not in (b'Weight', 'Weight') else 600 for ax in F.get_variation_axes()]); d = ImageDraw.Draw(m); d.text((216, 411), 'RivinityADS', font=F, fill=(16, 26, 21, 255)); d.text((215, 409), 'RivinityADS', font=F, fill=(214, 211, 202, 255)); m.save(A + 'printer.webp', quality=90, method=4); m.resize((760, round(m.size[1] * 760 / m.size[0])), Image.LANCZOS).save(A + 'printer_s.webp', quality=88, method=4)
f = A + 'x_s_desks_adm.webp'
if os.path.exists(f) and new(MD + 'help.webp', f): h = Image.open(f); W, HH = h.size; h.crop((round(W * .02), round(HH * .38), round(W * .29), round(HH * .38) + round(W * .27 * 980 / 895))).resize((895, 980), Image.LANCZOS).save(MD + 'help.webp', quality=86, method=4); done.append('help')
print(len(done), 'pictures', ' '.join(done))
