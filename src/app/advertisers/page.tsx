import type { Metadata } from 'next'
import { SiteRoot } from '@/components/reel/SiteRoot'
import { AdvNewPage } from '@/components/adv-new/AdvNewPage'
import { anFonts } from '@/components/adv-new/fonts'

export const metadata: Metadata = {
  title: 'Advertisers | RivinityADS',
  description: 'Reach buyers by city and region, set a budget, test creatives and track results in one console.',
}

// The previous page (src/components/site/AdvertisersPage) is kept, unused, so it can be swapped back.
export default function Page() {
  return (
    <SiteRoot>
      <AdvNewPage fonts={anFonts} />
    </SiteRoot>
  )
}
