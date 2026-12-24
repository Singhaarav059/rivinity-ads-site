// node site/creatives/shoot.mjs   renders every sample ad in ads.html to public/media/a_*.webp (transparent, twice the size it is shown at)
import { createRequire } from 'module'; import { execFileSync } from 'child_process'; import path from 'path'; import { fileURLToPath } from 'url'; import { mkdtempSync } from 'fs'; import { tmpdir } from 'os'
const { chromium } = createRequire(process.env.HOME + '/.claude/skills/motion-render/package.json')('playwright-core'), H = path.dirname(fileURLToPath(import.meta.url)), D = mkdtempSync(tmpdir() + '/ads')
const b = await chromium.launch({ channel: 'chrome', args: ['--allow-file-access-from-files'] }), p = await b.newPage({ viewport: { width: 1700, height: 4200 }, deviceScaleFactor: 2 })
await p.goto('file://' + H + '/ads.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500)
const ids = await p.$$eval('.a', (L) => L.map((x) => x.id)); for (const i of ids) await p.locator('#' + i).screenshot({ path: `${D}/${i}.png`, omitBackground: true })
await b.close(); execFileSync('python3', ['-c', `import sys,os
from PIL import Image
for i in sys.argv[3:]:
    m=Image.open(f'{sys.argv[1]}/{i}.png').convert('RGBA'); m.save(f'{sys.argv[2]}/{i}.webp',quality=88,method=6)`, D, path.join(H, '../../public/media'), ...ids]); console.log(ids.length, 'ads')
