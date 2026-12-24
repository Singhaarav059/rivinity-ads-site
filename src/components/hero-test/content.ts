/**
 * Copy for the /hero-test page. Cards and captions reuse the home page's
 * service list (src/data/reel.ts), so every card shows a real console screen.
 */
import { reelBuild, reelServices } from '@/data/reel'

export const heroTestCards = reelServices.map((s) => ({
  src: s.shot,
  href: s.href,
  title: s.title,
  description: s.body,
}))

export const heroTestCopy = {
  meta: {
    left: ['Worldwide', 'Brands & publishers'],
    center: { label: 'Launch Campaign', sub: 'Advertiser console', href: '/overview' },
  },
  title: ['All', 'our'],
  right: 'Tools',
  callout: 'one exchange',
  dock: {
    title: 'The ad exchange',
    marquee: reelBuild,
  },
}
