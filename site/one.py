# python3 one.py   the homepage only, quickly
from home import *
assets(); t = write('index.html', 'RivinityADS: the ad exchange for advertisers and publishers', 'Launch campaigns you can test first, or fill the ad slots on your own site. Twelve tools and three consoles on one exchange.', body(), home=True); print(len(t) // 1024, 'KB', t.count('\u2014'))
