import type { Metadata } from 'next'
import { SiteRoot } from '@/components/reel/SiteRoot'
import { PubNewPage } from '@/components/pub-new/PubNewPage'
import { anFonts } from '@/components/adv-new/fonts'

export const metadata: Metadata = {
  title: 'Publishers | RivinityADS',
  description: 'Add your website, paste one tag, create placements and track earnings.',
}

// The previous page (src/components/site/PublishersPage) is kept, unused, so it can be swapped back.
export default function Page() {
  return (
    <SiteRoot>
      <PubNewPage fonts={anFonts} />
    </SiteRoot>
  )
}
