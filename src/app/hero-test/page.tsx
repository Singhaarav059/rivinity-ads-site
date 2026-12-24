import type { Metadata } from 'next'
import { Caveat_Brush, Chivo_Mono, Inter_Tight } from 'next/font/google'
import HeroTest from '@/components/hero-test/HeroTest'

// Closest free matches to the reference's type: a tight grotesk, Chivo Mono (same face) and a brush script.
const sans = Inter_Tight({ subsets: ['latin'], weight: ['400', '600'], variable: '--ht-sans-font' })
const mono = Chivo_Mono({ subsets: ['latin'], weight: ['400', '600'], variable: '--ht-mono-font' })
const script = Caveat_Brush({ subsets: ['latin'], weight: '400', variable: '--ht-script-font' })

export const metadata: Metadata = {
  title: 'Hero test | RivinityADS',
  robots: { index: false, follow: false },
}

export default function HeroTestPage() {
  return <HeroTest fontClass={`${sans.variable} ${mono.variable} ${script.variable}`} />
}
