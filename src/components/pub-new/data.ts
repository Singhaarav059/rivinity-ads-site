/**
 * Publishers page (decignal.com home / applications / foundation sections),
 * filled only with existing RivinityADS copy (src/data/site.ts, landing.ts,
 * navigation.ts, reel.ts) and the console's own sample data
 * (src/data/publisher.ts: "mock examples; not real publisher data").
 */
import { publishersPage as P, formatsPage } from '@/data/site'
import { consoleShowcaseContent } from '@/data/landing'
import {
  mockPublisherStats,
  mockPublisherBalance,
  mockPublisherWebsites,
  mockPublisherPlacements,
  mockPublisherChecklist,
  mockPublisherPaymentMethods,
  publisherAdFormats,
} from '@/data/publisher'
import { publisherNavGroups } from '@/data/navigation'

/** The console's sample data is labelled as such wherever it shows. */
export const SAMPLE = 'Sample console data'

export const TONES = ['#469a6a', '#4a6fc4', '#7563bf', '#e1824e', '#b84d6c', '#4296a9']

const stat = (label: string) => mockPublisherStats.find((s) => s.label === label)?.value ?? ''
const site = mockPublisherWebsites[0]
const slot = mockPublisherPlacements[0]
const navHref = (label: string) =>
  publisherNavGroups.flatMap((g) => g.items).find((i) => i.label === label)?.href ?? '/publisher'

const places = P.hero.words.map((w) => w.replace(/\.$/, ''))
// "Add your site, paste one tag, and watch the slots fill."
const heroSteps = P.hero.body.split('. ')[1]?.replace(/\.$/, '') ?? ''

/** 1. Hero, after "Works where you work". */
export const works = {
  lines: [P.hero.lead, `${places.slice(0, -1).join(', ')} or ${places[places.length - 1]}.`] as const,
  line: P.hero.body.split('. ')[0] + '.',
  points: [
    { k: 'Add your site.', v: P.steps.items[1].body, icon: 'globe' as const },
    { k: 'Paste one tag.', v: P.steps.items[2].body, icon: 'code' as const },
    { k: 'Watch the slots fill.', v: P.steps.items[3].body, icon: 'rupee' as const },
  ],
  page: { domain: site.domain, slots: publisherAdFormats.slice(0, 4) },
  pageCap: { k: 'Your website:', v: heroSteps.charAt(0).toLowerCase() + heroSteps.slice(1) + '.' },
  console: {
    title: 'Earnings',
    balance: mockPublisherBalance,
    stats: mockPublisherStats.filter((s) => s.label !== 'Earnings'),
    rows: [
      { k: slot.name, v: `${slot.format} · ${slot.website}`, act: slot.status },
      { k: site.domain, v: site.category, act: site.status },
    ],
    // the app's bottom bar: the console's own page names
    bar: ['Dashboard', 'Earnings', 'Payments'],
  },
  consoleCap: { k: 'Publisher console:', v: 'websites, placements, earnings.' },
  primary: P.hero.primary,
  secondary: P.hero.secondary,
}

/** 2. Four steps, after "Three workflows to start with". */
const STEP_PAGE = ['Dashboard', 'Websites', 'Ad Placements', 'Earnings']
export const steps = {
  lines: P.steps.title,
  items: P.steps.items.map((s, i) => ({
    key: s.title,
    chip: `Step ${i + 1}`,
    title: s.title,
    say: s.body,
    page: STEP_PAGE[i],
    href: navHref(STEP_PAGE[i]),
    tone: TONES[i],
  })),
  open: 'Open in the console',
  checklist: mockPublisherChecklist,
  site,
  snippet: consoleShowcaseContent.embedSnippet,
  balance: mockPublisherBalance,
  methods: mockPublisherPaymentMethods.map((m) => m.label),
}

/** 3. Five ad formats, after "Six applications to look at first". */
export type FormatKind = (typeof formatsPage.formats)[number]['id']
export const formats = {
  lines: formatsPage.title,
  note: formatsPage.body,
  all: { label: 'See every format', href: '/ad-formats' },
  labels: { is: 'What it is', where: 'Where it shows' },
  items: formatsPage.formats.map((f, i) => ({ ...f, letter: f.name.charAt(0), tone: TONES[i] })),
}

/** 4. The tag, part by part, after "What each component does". Parts follow the tag copy's own sentence. */
export const parts = {
  lines: P.tag.title,
  lede: P.tag.body,
  snippet: consoleShowcaseContent.embedSnippet,
  slot,
  items: [
    { key: 'tag', name: 'Script tag', short: 'Copy the async script tag', where: 'Ad Placements', tone: TONES[1] },
    { key: 'id', name: 'Placement ID', short: 'Add your placement ID', where: 'Ad Placements', tone: TONES[2] },
    { key: 'spot', name: 'Position', short: 'Place it where the ad should appear', where: 'Your page markup', tone: TONES[3] },
    { key: 'test', name: 'Test', short: 'Test the placement before serving live traffic', where: 'Before live traffic', tone: TONES[0] },
  ],
  labels: { where: 'Where' },
}

/** 5. Console records, after "The records your teams already handle". Groups and pages follow the console's nav (navigation.ts). */
type Doc = { title: string; sub: string; fig: string; unit: string; cap: string; rows: [string, string, boolean?][]; used: { label: string; href: string }[] }
const link = (label: string) => ({ label, href: navHref(label) })
export const records = {
  lines: ['Publisher Console', 'Websites, placements, earnings'] as const,
  lede: P.cta.body,
  note: SAMPLE,
  groups: [
    {
      name: 'Inventory',
      tone: TONES[1],
      docs: [
        { title: 'Websites', sub: site.category, fig: String(mockPublisherWebsites.length), unit: 'website', cap: site.domain, rows: [['Status', site.status, site.status !== 'Verified'], ['Added', site.addedDate]], used: [link('Websites')] },
        { title: 'Ad Placements', sub: slot.website, fig: String(mockPublisherPlacements.length), unit: 'placement', cap: slot.name, rows: [['Format', slot.format], ['Status', slot.status, true]], used: [link('Ad Placements')] },
      ] as Doc[],
    },
    {
      name: 'Insights',
      tone: TONES[0],
      docs: [
        { title: 'Statistics', sub: 'Impressions', fig: stat('Impressions'), unit: '', cap: '', rows: [['Clicks', stat('Clicks')], ['CTR', stat('CTR')]], used: [link('Statistics'), link('Reports')] },
        { title: 'Earnings', sub: 'Publisher workspace', fig: mockPublisherBalance, unit: '', cap: '', rows: [], used: [link('Earnings')] },
      ] as Doc[],
    },
    {
      name: 'Money',
      tone: TONES[2],
      docs: [
        { title: 'Payments', sub: 'Payout methods', fig: String(mockPublisherPaymentMethods.length), unit: 'methods', cap: mockPublisherPaymentMethods.map((m) => m.label).join(' or '), rows: [], used: [link('Payments')] },
      ] as Doc[],
    },
  ],
}
