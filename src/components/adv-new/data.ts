/**
 * Advertisers page: the decignal.com/industries + /how-it-works layout,
 * filled only with existing Advertisers copy (src/data/site.ts,
 * src/data/advertisers.ts, src/data/reel.ts). Nothing here adds a new fact
 * or figure; this file only reshapes that content for the five sections.
 */
import { advertisersPage } from '@/data/site'
import { advArc, advDial, advExamples, advStack } from '@/data/advertisers'
import { reelFaq, reelFooter } from '@/data/reel'

/** Reference palette (decignal pack colours), reused card by card. */
export const PALETTE = ['#469a6a', '#4a6fc4', '#e1824e', '#b84d6c', '#e8be5d', '#f59e3d', '#7563bf', '#0d7d51', '#1f45b5', '#d99a0e', '#4296a9', '#9a55a6']

/** Readable ink on a colour (decignal's `inkOn`: WCAG contrast pick). */
export function inkOn(hex: string) {
  const m = /^#?([0-9a-f]{6})$/i.exec(hex.trim())
  if (!m) return '#fff'
  const [r, g, b] = [0, 2, 4].map((o) => {
    const c = parseInt(m[1].slice(o, o + 2), 16) / 255
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4
  })
  const l = 0.2126 * r + 0.7152 * g + 0.0722 * b
  return (l + 0.05) / 0.0662 > 1.05 / (l + 0.05) ? '#141615' : '#fff'
}

const hero = advertisersPage.hero
const places = hero.words.map((w) => w.replace(/\.$/, ''))

/** 1. Hero: the fan of report numbers. */
export const packs = {
  // "Reach buyers in" / "Delhi, Mumbai, Europe and APAC."
  lines: [hero.lead, `${places.slice(0, -1).join(', ')} and ${places[places.length - 1]}.`] as const,
  body: hero.body,
  link: hero.primary,
  cards: advArc.items.map((m, i) => ({
    key: m.title,
    title: m.title,
    value: m.example.value,
    sub: m.sub,
    list: [m.example.line, ...m.example.rows.map(([k, v]) => `${k} · ${v}`)],
    color: PALETTE[i % PALETTE.length],
  })),
}

/** 2. Four folders, one per kind of advertiser. */
export const four = {
  lines: advStack.title,
  body: advStack.body,
  items: advStack.cards.map((c, i) => ({
    key: c.title,
    name: c.title,
    who: c.examples.join(', '),
    tags: c.tags,
    link: c.link,
    recs: c.diagram.labels.slice(0, 3),
    color: PALETTE[i],
  })),
}

/** 3. Seven steps to live (decignal's six "ready" conditions). */
export const READY_TONES = ['#469a6a', '#4296a9', '#4a6fc4', '#e8be5d', '#7563bf', '#e1824e', '#b84d6c']
export const ready = {
  lines: advDial.title,
  items: advDial.steps.map((s) => ({ key: s.key, label: s.title, text: s.line })),
  done: advDial.done.title,
  cta: hero.primary,
}

/** 4. Three example campaigns: brief → setup → pre-flight → next step. */
export type CheckKind = 'full' | 'soft' | 'open'
/** Checks run per variant, in this order (advArc: "size, format, content policy and a landing page"). */
const CHECKS = 4
/** Which check failed, from each example's own pre-flight sentence. */
const FAILS: Record<string, { variant: number; check: number; kind: CheckKind }[]> = {
  // "one needs a new image size and a working landing page"
  city: [
    { variant: 2, check: 0, kind: 'soft' },
    { variant: 2, check: 3, kind: 'open' },
  ],
  // "The display ad fails size"
  product: [{ variant: 1, check: 0, kind: 'soft' }],
  app: [],
}
export const CASE_TONES: Record<CheckKind, string> = { full: '#4a6fc4', soft: '#e1824e', open: '#b84d6c' }

export const cases = {
  lines: advExamples.title,
  lede: advExamples.body,
  steps: advExamples.rowLabels,
  sheetTitle: advExamples.rowLabels[2],
  items: advExamples.tabs.map((t) => {
    const variants = t.grid.total / CHECKS
    const fails = FAILS[t.id] ?? []
    const groups = t.grid.states.map((s) => ({ kind: s.kind as CheckKind, n: s.count, label: s.label }))
    const variantsGrid = Array.from({ length: variants }, (_, v) =>
      Array.from({ length: CHECKS }, (_, c) => {
        const kind = fails.find((f) => f.variant === v && f.check === c)?.kind ?? 'full'
        return groups.findIndex((g) => g.kind === kind)
      }),
    )
    return {
      key: t.id,
      tab: t.tab,
      title: t.title,
      link: t.link,
      result: t.grid.result,
      total: t.grid.total,
      groups,
      variants: variantsGrid,
      steps: t.rows,
    }
  }),
}

/** 5. The FAQ binder rack. Groups and short spine labels sort the existing questions. */
const SHORT = ['Platform fee', 'Targeting', 'Approval time', 'Ad tag', 'Ad testing']
const GROUP_OF = [0, 1, 1, 2, 1]
export const faq = {
  lines: reelFaq.title,
  help: reelFaq.body,
  helpLink: reelFooter.contact,
  groups: ['Pricing', 'Campaigns', 'Publishers'],
  items: reelFaq.items.map((f, i) => ({ q: f.q, a: f.a, short: SHORT[i], g: GROUP_OF[i] })),
}
