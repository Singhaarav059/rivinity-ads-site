# python3 sheet.py out.jpg cols width a.png b.png ...
import sys
from PIL import Image
o,c,w,*F=sys.argv[1:]; c=int(c); w=int(w); L=[Image.open(f).convert('RGB') for f in F]; L=[m.resize((w,round(m.size[1]*w/m.size[0])),Image.LANCZOS) for m in L]; h=max(m.size[1] for m in L); r=-(-len(L)//c); S=Image.new('RGB',(c*(w+6)-6,r*(h+6)-6),'#f0f')
for i,m in enumerate(L): S.paste(m,((i%c)*(w+6),(i//c)*(h+6)))
S.save(o,quality=90); print(S.size)
