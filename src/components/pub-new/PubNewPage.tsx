'use client'

import { SiteShell } from '@/components/reel/SiteShell'
import { Cta } from '@/components/reel/Cta'
import { publishersPage } from '@/data/site'
import { Works } from './Works'
import { Steps } from './Steps'
import { Formats } from './Formats'
import { Layers } from './Layers'
import { Records } from './Records'
import '../adv-new/adv-new.css'
import './pub-new.css'

/** `fonts` comes from the server page (next/font runs there). Shares the Advertisers page's tokens (.an). */
export function PubNewPage({ fonts }: { fonts: string }) {
  return (
    <SiteShell className="pn-shell">
      <div className={`an pn ${fonts}`}>
        <Works />
        <Steps />
        <Formats />
        <Layers />
        <Records />
      </div>
      {/* the previous page's closing CTA card, outside .an so it keeps the site's own widths */}
      <Cta data={publishersPage.cta} band={false} />
    </SiteShell>
  )
}
