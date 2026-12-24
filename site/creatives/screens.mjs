// node site/creatives/screens.mjs   the running consoles (npm run dev -- -p 4340), photographed for the laptop and phone pictures on the site -> public/media/cs_*.webp and ph_*.webp
import { createRequire } from 'module'; import { execFileSync } from 'child_process'; import { mkdtempSync } from 'fs'; import { tmpdir } from 'os'; import path from 'path'; import { fileURLToPath } from 'url'
const { chromium } = createRequire(process.env.HOME + '/.claude/skills/motion-render/package.json')('playwright-core'), H = path.dirname(fileURLToPath(import.meta.url)), D = mkdtempSync(tmpdir() + '/cs'), B = process.env.BASE || 'http://localhost:4340'
const L = [['advertiser', '/overview'], ['publisher', '/publisher'], ['admin', '/admin'], ['tester', '/ad-tester']], b = await chromium.launch({ channel: 'chrome' }), hide = 'nextjs-portal { display: none !important }'
for (const [n, u] of L) for (const [k, w, h, m] of [['cs', 1440, 903, false], ['ph', 390, 845, true]]) { const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: m ? 2 : 1.25, isMobile: m, hasTouch: m }); await p.goto(B + u, { waitUntil: 'load', timeout: 45000 }); await p.addStyleTag({ content: hide }); await p.waitForTimeout(3200); await p.screenshot({ path: `${D}/${k}_${n}.png` }); await p.close() }
await b.close(); execFileSync('python3', ['-c', `import sys,glob,os
from PIL import Image
for f in glob.glob(sys.argv[1]+'/*.png'):
    n=os.path.basename(f)[:-4]; m=Image.open(f).convert('RGB')
    if n.startswith('cs'): m=m.resize((1600,round(m.size[1]*1600/m.size[0])),Image.LANCZOS); m.resize((800,round(m.size[1]/2)),Image.LANCZOS).save(f'{sys.argv[2]}/{n}_s.webp',quality=86)
    m.save(f'{sys.argv[2]}/{n}.webp',quality=88)`, D, path.join(H, '../../public/media')]); console.log(L.length * 2, 'screens')
