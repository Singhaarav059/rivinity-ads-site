'use client'

import { useEffect, useState } from 'react'
import { ScrollTrigger } from './kit'
import './story.css'
import { SiteShell } from './SiteShell'
import { Hero } from './Hero'
import { Problem } from './Problem'
import { OnTop } from './OnTop'
import { Work } from './Work'
import { Services } from './Services'
import { Steps } from './Steps'
import { AudienceStack } from '@/components/site/adv/AudienceStack'
import { StackWidget } from '@/components/site/adv/StackWidget'
import { CampaignDial } from '@/components/site/adv/CampaignDial'
import { FormatOrbit } from '@/components/site/adv/FormatOrbit'
import { MetricArc } from '@/components/site/adv/MetricArc'
import '@/components/site/adv/adv.css'
import '@/components/site/adv/adv-home.css'
import { homeArc, homeDial, homeOrbit, homeStack } from '@/data/home'
import { Faq } from './Faq'
import { Cta } from './Cta'

export function ReelHome() {
  const [ready, setReady] = useState(false)

  // No intro screen: the page shows at once, and the hero plays its entrance a frame after mount.
  useEffect(() => {
    const t = setTimeout(() => setReady(true), 60)
    return () => clearTimeout(t)
  }, [])

  useEffect(() => {
    if (ready) requestAnimationFrame(() => ScrollTrigger.refresh())
  }, [ready])

  return (
    <SiteShell ready={ready} className="rl-story">
      <Hero ready={ready} />
      <Problem />
      <OnTop />
      <Work />
      <Services />
      <Steps />
      {/* copies of four Advertisers page sections, with home page content;
          the adv class gives them the group colours they are styled with */}
      <div className="adv adv--home">
        <AudienceStack data={homeStack} variant="home" visual={(c) => <StackWidget kind={c.diagram.kind} />} />
        <CampaignDial data={homeDial} review={false} />
        <FormatOrbit data={homeOrbit} />
        <MetricArc data={homeArc} />
      </div>
      <Faq />
      <Cta />
    </SiteShell>
  )
}
