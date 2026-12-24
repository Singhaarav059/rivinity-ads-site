'use client'

import { SiteShell } from '@/components/reel/SiteShell'
import { Cta } from '@/components/reel/Cta'
import { advertisersPage } from '@/data/site'
import { Packs } from './Packs'
import { Four } from './Four'
import { Ready } from './Ready'
import { Cases } from './Cases'
import { Rack } from './Rack'
import './adv-new.css'

/** `fonts` comes from the server page (next/font runs there). */
export function AdvNewPage({ fonts }: { fonts: string }) {
  return (
    <SiteShell className="an-shell">
      <div className={`an ${fonts}`}>
        <Packs />
        <Four />
        <Ready />
        <Cases />
        <Rack />
      </div>
      {/* the previous page's closing CTA card, outside .an so it keeps the site's own widths */}
      <Cta data={advertisersPage.cta} band={false} />
    </SiteShell>
  )
}
