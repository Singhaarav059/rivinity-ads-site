/**
 * Home page copies of four Advertisers page sections (same layout and motion,
 * see src/components/site/adv), written for the whole exchange: advertisers,
 * publishers and the teams around them. Figures reuse the console's own sample
 * data (src/data/advertiser.ts and src/data/publisher.ts), so nothing here
 * disagrees with the consoles. Every example is illustrative.
 */
import { advArc, advDial, advOrbit, advStack, type AdvTone } from './advertisers'

type Link = { label: string; href: string }

/** "Built around…" copy: stacking cards, one per way into the exchange. */
export const homeStack: typeof advStack = {
  eyebrow: 'Who it is for',
  title: ['One exchange,', 'four ways in'],
  body: 'Advertisers, publishers and the teams around them use the same exchange. Each one starts from what they need and works in a console made for it.',
  examplesLabel: 'Where they start',
  cards: [
    {
      tone: 'green' as AdvTone,
      tags: 'Campaigns · Targeting',
      title: 'Advertisers',
      body: 'Set a budget, choose countries, regions or cities with a radius around them, and launch from the Advertiser Console.',
      examples: ['City campaign', 'Regional launch', 'Global reach'],
      link: { label: 'Launch Campaign', href: '/overview' } as Link,
      diagram: { kind: 'radius' as const, labels: ['Mumbai', '+25 km radius', 'Budget ₹50,000'] },
    },
    {
      tone: 'lilac' as AdvTone,
      tags: 'Websites · Earnings',
      title: 'Publishers',
      body: 'Add one async tag, create placements on your websites, and track earnings and payouts in one place.',
      examples: ['News site', 'Blog', 'Community forum'],
      link: { label: 'Become a publisher', href: '/publishers' } as Link,
      diagram: { kind: 'variants' as const, labels: ['Website', 'Placement', 'Verified', 'Earning'] },
    },
    {
      tone: 'coral' as AdvTone,
      tags: 'Ad tester · Formats',
      title: 'Creative teams',
      body: 'Preview a creative as native, display or video before it runs, then launch the variant that passes its checks.',
      examples: ['New banner', 'Video cut', 'Native headline'],
      link: { label: 'Open the ad tester', href: '/ad-tester' } as Link,
      diagram: { kind: 'funnel' as const, labels: ['Preview', 'Check', 'Launch'] },
    },
    {
      tone: 'olive' as AdvTone,
      tags: 'Reports · Export',
      title: 'Teams that report',
      body: 'Follow impressions, clicks, CTR and spend for every campaign, then export the report as CSV to share.',
      examples: ['Weekly report', 'Client review', 'Budget check'],
      link: { label: 'Open the consoles', href: '/overview?view=campaigns' } as Link,
      diagram: { kind: 'reports' as const, labels: ['Report 1', 'Report 2', 'Report 3', 'CSV'] },
    },
  ],
  foot: { text: 'Not sure where you fit? Ask us.', link: { label: 'Talk to us', href: '/contact' } as Link },
}

/** "Seven steps" copy: the publisher side, from sign-up to payout. */
export const homeDial: typeof advDial = {
  eyebrow: 'Illustrative setup',
  title: ['One website,', 'seven steps to earn'],
  ref: 'Illustrative example · A publisher website',
  body: 'A publisher adds a website to the exchange. It has to pass verification and get its ad tag on the page before ads can fill its placements.',
  steps: [
    { key: 'signup', tone: 'green' as AdvTone, node: 'Sign up', stage: 'Input', title: 'Sign up', line: 'Create a publisher account', center: ['Publisher', 'Account'] },
    { key: 'website', tone: 'lilac' as AdvTone, node: 'Website', stage: 'Input', title: 'Website', line: 'Add the website you want to earn from', center: ['Website', 'Added'] },
    { key: 'verify', tone: 'olive' as AdvTone, node: 'Verification', stage: 'Setup', title: 'Verification', line: 'The website is checked before any ad can serve on it', center: ['Website', 'Verified'] },
    { key: 'placement', tone: 'coral' as AdvTone, node: 'Placement', stage: 'Setup', title: 'Placement', line: 'Create a placement and choose its ad format', center: ['Placement', 'Banner'] },
    { key: 'tag', tone: 'lilac' as AdvTone, node: 'Ad tag', stage: 'Check', title: 'Ad tag', line: 'Paste one async tag on the page', center: ['1 tag', 'Async'] },
    { key: 'serve', tone: 'coral' as AdvTone, node: 'Ads serve', stage: 'Next step', title: 'Ads serve', line: 'Approved campaigns start filling the placement', center: ['Ads', 'Serving'] },
    { key: 'earn', tone: 'green' as AdvTone, node: 'Earnings', stage: 'Result', title: 'Earnings', line: 'Earnings build up, and payouts go out by UPI or bank transfer', center: ['Earnings', 'Payouts'] },
  ],
  done: { stage: 'Earning', title: 'Your website earns', line: 'Websites, placements, earnings and payouts stay in one Publisher Console.' },
  draft: {
    label: 'Website setup',
    name: 'Example website',
    status: 'Not yet serving',
    stats: [
      { value: '1', label: 'Website added', tone: 'green' as AdvTone },
      { value: '2', label: 'Placements made', tone: 'lilac' as AdvTone },
      { value: '1', label: 'Step to finish', tone: 'coral' as AdvTone },
    ],
    head: ['Item', 'Checked against', 'Status'],
    rows: [
      { item: ['Website', 'example.com'], against: 'Website verification', status: 'Passed', kind: 'ok' as const },
      { item: ['Placement', 'Banner 728×90'], against: 'Ad tag found on the page', status: 'Add tag', kind: 'warn' as const },
      { item: ['Payout', 'UPI'], against: 'Payout method saved', status: 'Passed', kind: 'ok' as const },
    ],
    asideTitle: 'Add the ad tag before the placement starts serving.',
    aside: 'The console keeps every setup step visible. You paste the tag, check again and start earning.',
    note: 'Illustrative setup. It shows what the console prepares, not a real publisher’s earnings.',
  },
}

/** "Formats" copy: the same six units, seen from both sides of the exchange. */
export const homeOrbit: typeof advOrbit = {
  eyebrow: 'Formats',
  title: ['Every format,', 'one exchange'],
  body: 'Advertisers buy them and publishers serve them: native, display, video, push, banner and social bar, each checked at its own size.',
  sample: { label: 'Sample creative', value: 'Nila Botanics and LedgerLeaf' },
  tiles: [
    { key: 'native' as const, label: 'Native 1.91:1', tone: 'green' as AdvTone },
    { key: 'display' as const, label: 'Display 300×250', tone: 'lilac' as AdvTone },
    { key: 'video' as const, label: 'Video 16:9', tone: 'coral' as AdvTone },
    { key: 'push' as const, label: 'Push', tone: 'olive' as AdvTone },
    { key: 'banner' as const, label: 'Banner 728×90', tone: 'green' as AdvTone },
    { key: 'social' as const, label: 'Social bar', tone: 'lilac' as AdvTone },
  ],
  columns: [
    { tone: 'green' as AdvTone, title: 'For advertisers', body: 'Run one format or several in the same campaign.' },
    { tone: 'lilac' as AdvTone, title: 'For publishers', body: 'Create a placement for the format your page fits.' },
    { tone: 'coral' as AdvTone, title: 'For both', body: 'Impressions, clicks and CTR reported in each console.' },
  ],
  bar: { strong: 'Want to see them at size?', text: 'Every format, shown as it runs on a page.', link: { label: 'See every format', href: '/ad-formats' } as Link },
}

/** "Numbers" copy: twelve figures in four groups, from both consoles. */
export const homeArc: typeof advArc = {
  eyebrow: 'Tracked',
  title: ['The numbers both', 'sides can see.'],
  body: 'Advertisers follow delivery and spend; publishers follow what their placements earn. Each console shows its own side.',
  shownLabel: 'Shown in',
  exampleLabel: 'Illustrative example',
  groups: [
    { key: 'reach', label: 'Reach', tone: 'green' as AdvTone },
    { key: 'buy', label: 'Advertiser side', tone: 'lilac' as AdvTone },
    { key: 'sell', label: 'Publisher side', tone: 'olive' as AdvTone },
    { key: 'checks', label: 'Checks', tone: 'coral' as AdvTone },
  ],
  items: [
    { group: 'reach', title: 'Impressions', sub: 'Ads shown on publisher pages', body: 'Every time an ad appears on a publisher page, counted for the campaign and for the placement that showed it.', shown: 'Reports, Statistics', example: { value: '58,240', unit: 'impressions', line: 'One campaign over two weeks', rows: [['Delhi', '31,400'], ['Mumbai', '26,840']] } },
    { group: 'reach', title: 'Clicks', sub: 'Visits sent to the advertiser', body: 'Clicks from the ad to the landing page, counted for both sides.', shown: 'Reports, Statistics', example: { value: '432', unit: 'clicks', line: 'From 58,240 impressions', rows: [['Native', '281'], ['Display', '151']] } },
    { group: 'reach', title: 'CTR', sub: 'Clicks per hundred impressions', body: 'Click-through rate, so advertisers see the stronger creative and publishers see the stronger placement.', shown: 'Reports, Statistics', example: { value: '0.74%', unit: 'CTR', line: '432 clicks from 58,240 impressions', rows: [['Variant A', '0.81%'], ['Variant B', '0.66%']] } },
    { group: 'buy', title: 'Wallet', sub: 'Funds ready to spend', body: 'Advertisers fund the wallet by card or UPI, and campaigns draw from it as they deliver.', shown: 'Finance, Add funds', example: { value: '₹48,704.16', unit: 'in the wallet', line: 'After two weeks of delivery', rows: [['Added by UPI', '₹50,000'], ['Used', '₹1,295.84']] } },
    { group: 'buy', title: 'CPM', sub: 'Cost per thousand impressions', body: 'What a thousand impressions cost, shown next to the spend it adds up to.', shown: 'Reports, Finance', example: { value: '₹22.25', unit: 'CPM', line: '58,240 impressions for ₹1,295.84', rows: [['Impressions', '58,240'], ['Spend', '₹1,295.84']] } },
    { group: 'buy', title: 'Conversions', sub: 'What the clicks led to', body: 'Conversions counted for each campaign, with the cost of each one.', shown: 'Reports, Conversion tracking', example: { value: '18', unit: 'conversions', line: 'From 432 clicks', rows: [['Cost per conversion', '₹72.00'], ['Conversion rate', '4.17%']] } },
    { group: 'sell', title: 'Balance', sub: 'Earnings ready for payout', body: 'What a publisher has earned and not yet withdrawn, shown in the Publisher Console.', shown: 'Earnings', example: { value: '₹1,245.50', unit: 'balance', line: 'Sample publisher balance', rows: [['Payout by', 'UPI'], ['Or by', 'Bank transfer']] } },
    { group: 'sell', title: 'Placements', sub: 'Spaces ads can fill', body: 'Each placement has its own format and its own results, so a publisher sees which spaces earn.', shown: 'Placements, Statistics', example: { value: '2', unit: 'placements', line: 'On one verified website', rows: [['Banner 728×90', 'Serving'], ['Native', 'Serving']] } },
    { group: 'sell', title: 'Websites', sub: 'Sites added to the exchange', body: 'Every website is verified before ads serve on it, and its status stays visible.', shown: 'Websites', example: { value: '1', unit: 'website', line: 'Verified, with its ad tag added', rows: [['Verification', 'Passed'], ['Ad tag', 'Added']] } },
    { group: 'checks', title: 'Pre-flight checks', sub: 'Tested before spend', body: 'Each creative is checked for size, format, content policy and a landing page that loads.', shown: 'Ad tester', example: { value: '4', unit: 'checks', line: 'Run on every variant', rows: [['Variant A', '4 of 4'], ['Variant B', '3 of 4']] } },
    { group: 'checks', title: 'Approval status', sub: 'Reviewed before delivery', body: 'A campaign shows whether it is waiting, approved or sent back, so nothing serves unreviewed.', shown: 'Campaigns', example: { value: '1', unit: 'campaign waiting', line: 'Submitted and waiting for an admin', rows: [['City campaign', 'Waiting'], ['Regional launch', 'Approved']] } },
    { group: 'checks', title: 'Website verification', sub: 'Checked before ads serve', body: 'A publisher website is checked before it can show ads, and its result stays in the console.', shown: 'Websites', example: { value: '1', unit: 'website checked', line: 'Before its first ad', rows: [['Status', 'Passed'], ['Ads', 'Can serve']] } },
  ],
}

/**
 * Crafted console objects on the left of the home "four ways in" cards (one per
 * diagram kind, see StackWidget.tsx). Every figure is the console's own sample data.
 */
export const homeStackWidgets = {
  radius: { kicker: 'CAMPAIGN PASS · CITY', city: 'MUMBAI', line: 'RADIUS 25 KM · 2 WEEKS', budgetLabel: 'BUDGET', budget: 50000, stamp: 'SET' },
  variants: {
    kicker: 'PUBLISHER PAYOUT',
    balanceLabel: 'Balance',
    balance: 1245.5,
    rows: [
      ['Website', 'Verified'],
      ['Placements', '2'],
    ] as [string, string][],
    payLabel: 'PAY BY',
    stamp: 'UPI',
  },
  funnel: { kicker: 'PRE-FLIGHT', formats: ['Native', 'Display', 'Video'], sponsored: 'Sponsored', checks: ['Size', 'Format', 'Policy', 'Landing page'] },
  reports: {
    kicker: 'CAMPAIGN REPORT',
    rows: [
      ['Impressions', '58,240'],
      ['Clicks', '432'],
      ['CTR', '0.74%'],
      ['Spend', '₹1,295.84'],
    ] as [string, string][],
    tag: 'CSV',
  },
}
