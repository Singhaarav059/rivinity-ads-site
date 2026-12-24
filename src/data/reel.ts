// Copy for the reel-style home page. Every line comes from RivinityADS's own
// data (landing.ts, console screens, public/console-steps); nothing here is a
// customer claim.
import { exchangeArchitectureContent, landingFooter, PLATFORM_FEE_LABEL } from './landing'

export const reelNav = {
  brand: 'RivinityADS',
  links: [
    { label: 'Home', href: '/' },
    { label: 'Advertisers', href: '/advertisers' },
    { label: 'Publishers', href: '/publishers' },
    { label: 'Ad formats', href: '/ad-formats' },
    { label: 'Contact', href: '/contact' },
  ],
  login: { label: 'Log in', href: '/login' },
  cta: { label: 'Launch Campaign', href: '/overview' },
}

export const reelHero = {
  lead: 'From Idea',
  to: 'to',
  words: ['Campaign.', 'Ad.', 'Launch.'],
  body: 'Plan campaigns across global markets, target cities and regions, and track delivery alongside publisher earnings.',
  primary: { label: 'Launch Campaign', href: '/overview' },
  secondary: { label: 'See the consoles', href: '#work' },
  // console screens shown as tilted devices, left to right
  shots: [
    { src: '/reel/traffic-chart.jpg', kind: 'browser' },
    { src: '/reel/admin.jpg', kind: 'laptop' },
    { src: '/reel/m-ad-tester.jpg', kind: 'phone' },
    { src: '/reel/reports.jpg', kind: 'browser' },
    { src: '/reel/m-campaigns.jpg', kind: 'phone' },
    { src: '/reel/campaigns.jpg', kind: 'laptop' },
    { src: '/reel/ad-tester.jpg', kind: 'tablet' },
    { src: '/reel/m-traffic-chart.jpg', kind: 'phone' },
    { src: '/reel/campaigns_new.jpg', kind: 'browser' },
  ] as const,
}

/** Right under the hero: the problem RivinityADS solves, with a small flow drawing. */
export const reelProblem = {
  title: 'A campaign does not start at the ad',
  // `live` is the last word of the lead and gets the lime highlight
  lead: "A shop owner has an offer in a WhatsApp note. The creative sits in a design file. The budget lives in a spreadsheet and the cities in someone's head. The pieces are there, but someone still has to bring them together, check them and get the campaign",
  live: 'live',
  body: 'RivinityADS puts that work in one place: the brief, the creative, the targeting and the budget, ready to run on publisher sites.',
  inputs: [
    { label: 'Offer note', tone: 'green' },
    { label: 'Creative', tone: 'lilac' },
    { label: 'Cities', tone: 'olive' },
    { label: 'Budget', tone: 'coral' },
  ] as const,
  result: { title: 'Campaign live', sub: 'On publisher sites' },
}

export const reelWork = {
  title: ['Real consoles', 'for real campaigns.'],
  aside: 'Advertiser, publisher, and admin tools. Every card opens the live console.',
  asideLink: { label: 'Open the consoles', href: '/overview?view=campaigns' },
  cards: [
    {
      title: 'Advertiser Console',
      sub: 'Campaigns, ad tester, reports',
      year: 'Campaigns',
      tone: 'lime',
      href: '/overview?view=campaigns',
      shots: ['/reel/campaigns.jpg', '/reel/reports.jpg', '/reel/m-ad-tester.jpg'],
    },
    {
      title: 'Publisher Console',
      sub: 'Websites, placements, earnings',
      year: 'Publishers',
      tone: 'lilac',
      href: '/publisher/placements',
      shots: ['/reel/publisher_placements.jpg', '/reel/publisher_earnings.jpg', '/reel/m-publisher_statistics.jpg'],
    },
  ],
}

export const reelStatement = {
  lines: ['One exchange. One process.', 'From idea to campaign.'],
  aside: 'Campaign setup, review, and delivery in one place, for brands and publishers worldwide.',
  link: { label: 'Explore features', href: '#features' },
}

export const reelServices = [
  {
    title: 'Campaign Posting',
    sub: 'Budget, audience, placements',
    body: 'Set a budget, choose audiences by city or region worldwide, and select placements.',
    tags: ['Budget', 'Cities', 'Regions'],
    shot: '/reel/campaigns_new.jpg',
    href: '/campaigns/new',
  },
  {
    title: 'Pre-flight Ad Tester',
    sub: 'Preview, variants, landing page',
    body: 'Preview creative formats and check landing pages before submitting a campaign for review.',
    tags: ['Native', 'Display', 'A/B variant'],
    shot: '/reel/ad-tester.jpg',
    href: '/ad-tester',
  },
  {
    title: 'Admin Approval',
    sub: 'Review queue and checks',
    body: 'Review campaign details and creative checks before approving ads for delivery.',
    tags: ['Review queue', 'Approve', 'Reject'],
    shot: '/reel/admin_campaigns.jpg',
    href: '/admin/campaigns',
  },
  {
    title: 'Live Delivery',
    sub: 'Impressions and eCPM',
    body: 'Track delivery and forecast impressions across publisher inventory in multiple regions.',
    tags: ['Impressions', 'eCPM', 'Regions'],
    shot: '/reel/traffic-chart.jpg',
    href: '/traffic-chart',
  },
  {
    title: 'Publisher Script Studio',
    sub: 'Tag and placements',
    body: 'Prepare a publisher tag and manage placements from the publisher console.',
    tags: ['Async tag', 'Placement ID'],
    shot: '/reel/publisher_placements.jpg',
    href: '/publisher/placements',
    hot: 'One line of script',
  },
  {
    title: 'Reports & Tracking',
    sub: 'Reports and conversions',
    body: 'Compare impressions, clicks, CTR and spend, and track conversions per campaign.',
    tags: ['CTR', 'Spend', 'Export CSV'],
    shot: '/reel/reports.jpg',
    href: '/overview',
  },
  {
    title: 'Wallet & Payouts',
    sub: 'Funds and earnings',
    body: 'Fund your advertiser wallet by card or UPI; publishers see earnings and payouts.',
    tags: ['Add funds', 'Earnings', 'Payouts'],
    shot: '/reel/finance.jpg',
    href: '/overview?view=billing',
  },
]

export const reelBuildLabel = 'Placements we fill'
export const reelBuild = ['Banner', 'Native', 'Popunder', 'Push', 'Social bar', 'Video 16:9']

export const reelSteps = {
  title: ['From idea to campaign,', 'step by step.'],
  body: 'One flow from the first budget to live delivery. Clear steps, no black box.',
  link: { label: 'Post an ad', href: '/campaigns/new' },
  steps: [
    { title: 'Campaign Posting', body: 'Fund, target a city or region, pick placements.', icon: 'bulb' },
    { title: 'Pre-flight Tester', body: 'Preview the creative and check the landing page.', icon: 'cursor' },
    { title: 'Admin Approval', body: 'Details and creative reviewed before delivery.', icon: 'shield' },
    { title: 'Publisher Script', body: 'Publishers add one async tag with a placement ID.', icon: 'code' },
    { title: 'Ad Slot', body: 'The slot on the page fills with your ad.', icon: 'slot' },
    { title: 'Live Delivery', body: 'Track impressions across inventory worldwide.', icon: 'rocket' },
  ],
}

export const reelFounder = {
    hello: 'Hello,',
  name: "I'm Prakhar",
  swap: "I'm building an ad exchange",
  role: 'Founder, RivinityADS',
  body: 'RivinityADS gives advertisers one console to fund, target, test and launch campaigns, and gives publishers verified slots that pay. You talk straight to the founder, from the first campaign to live delivery.',
  primary: { label: 'Launch Campaign', href: '/overview' },
  secondary: { label: 'Become a publisher', href: '/publishers' },
  card: { name: 'Prakhar', role: 'Founder', id: 'RIV-0001' },
  toolsLabel: 'Built with',
}

export const reelVoices = {
  items: [
    {
      role: 'Advertisers',
      quote: 'Set a budget, choose audiences by city or region, test the creative pre-flight, and watch delivery live.',
      meta: 'From the advertiser console',
      shot: '/reel/campaigns.jpg',
      href: '/advertisers',
    },
    {
      role: 'Publishers',
      quote: 'Add one async tag, create placements on your websites, and track earnings and payouts in one place.',
      meta: 'From the publisher console',
      shot: '/reel/publisher_placements.jpg',
      href: '/publishers',
    },
    {
      role: 'Admins',
      quote: 'Review every campaign and creative before it serves, then follow platform revenue and the review queue.',
      meta: 'From the admin console',
      shot: '/reel/admin.jpg',
      href: '/admin',
    },
  ],
  link: 'Open console',
}

export const reelAfter = {
  words: 'Launching is just the beginning. We stay with every campaign after launch, keep delivery live, safe and on budget, and help you grow with reports built for your business.',
  left: {
    eyebrow: 'After launch',
    title: ["We don't disappear", 'after launch.'],
    body: 'Delivery, approvals and wallet checks handled in the same console that launched it.',
    rows: [
      ['Spring promo', 'Live'],
      ['Creative B', 'Approved'],
      ['Daily budget', 'On track'],
      ['dailynews.com slot', 'Serving'],
      ['Landing page', 'Checked'],
    ] as [string, string][],
  },
  right: {
    eyebrow: 'Optional, per campaign',
    title: 'Conversion Tracking',
    body: 'Follow every visit from the ad slot to a conversion. Set it up per campaign.',
    chip: 'New conversion',
  },
  tags: ['Traffic chart', 'Reports', 'Conversion tracking', 'Export CSV'],
}

export const reelFaq = {
  title: ['Questions', 'advertisers ask.'],
  body: 'Still have a question? Open a ticket with support.',
  items: [
    {
      q: 'How does the platform fee work?',
      a: `${PLATFORM_FEE_LABEL} is the platform charge shown for campaigns. Card, wallet, or payment-provider charges may apply separately.`,
    },
    {
      q: 'Can I target audiences outside India?',
      a: 'Yes. Choose available countries, regions, or cities when setting up a campaign. Inventory and targeting options depend on the selected market.',
    },
    {
      q: 'How long does creative approval take?',
      a: 'Creative reviews are targeted for approval in under 15 minutes. Actual review times may vary.',
    },
    {
      q: 'How do publishers add the ad tag?',
      a: 'Copy the async <script> tag, add your placement ID, and place it in the page markup where the ad should appear. Test the placement before serving live traffic.',
    },
    {
      q: 'Can I test an ad before it goes live?',
      a: 'Yes. The pre-flight Ad Tester previews native and display formats, runs A and B variants, and checks the destination URL before you submit.',
    },
  ],
}

export const reelCta = {
  pill: 'Native, display and video',
  top: 'HAVE AN AD?',
  lead: "LET'S",
  words: ['LAUNCH IT.', 'TEST IT.', 'RUN IT.'],
  body: 'Create a campaign in minutes. Test it pre-flight before a rupee is spent.',
  primary: { label: 'Launch Campaign', href: '/overview' },
  secondary: { label: 'Become a publisher', href: '/publishers' },
}

export const reelBrandBand = { left: 'Rivinity', right: 'ADS', subLeft: 'Ad exchange', subRight: 'From idea to campaign' }

export const reelFooter = {
  line: 'RivinityADS is an ad exchange for brands and publishers worldwide.',
    columns: [
    ...landingFooter.columns,
    {
      heading: 'Consoles',
      links: [
        { label: 'Campaigns', href: '/overview?view=campaigns' },
        { label: 'Ad Tester', href: '/ad-tester' },
        { label: 'Publisher', href: '/publisher' },
        { label: 'Support', href: '/support' },
      ],
    },
  ],
  contactLabel: 'Contact',
  contact: { label: 'Open a ticket', href: '/support' },
  copyright: landingFooter.copyright,
  note: 'Questions about a campaign, a placement or a payout go to support.',
}

// Live board: sample rows built from the exchange data in landing.ts
// (example publisher domains and campaigns, not live traffic).
export const reelBoard = {
  title: ['Every slot,', 'as it serves.'],
  body: 'Publisher slots, the campaign each one carries and where it runs. A sample board built from the exchange view in the console.',
  note: 'Sample data',
  cols: ['Slot', 'Format', 'Region', 'Status'],
  slots: exchangeArchitectureContent.publisherSlots.map((p) => p.domain),
  formats: ['Native 1.91:1', 'Display 300x250', 'Video 16:9', 'Banner 728x90'],
  regions: exchangeArchitectureContent.campaigns.map((c) => c.region),
  statuses: ['Serving', 'Approved', 'Review', 'Live'],
  link: { label: 'Open the traffic chart', href: '/traffic-chart' },
}

/**
 * Home page, after "The problem": RivinityADS works on top of what advertisers and
 * publishers already use. Every item comes from what the consoles offer today
 * (ad tag, formats, pre-flight checks, postback, reports, wallet and payouts).
 * `icon` is a lucide-react icon name, mapped in OnTop.tsx.
 */
export const reelOnTop = {
  title: ['No rip and replace', 'RivinityADS runs on top'],
  body: 'RivinityADS works with what you already have. Your website, your creatives, your landing pages and your way of paying stay as they are; one ad tag and one postback link connect them.',
  badge: 'connected',
  rail: { lead: 'RivinityADS', text: 'connects all five', note: 'Nothing is replaced or moved out' },
  legend: 'In the consoles today',
  link: { label: 'See every ad format', href: '/ad-formats' },
  // `tone` tints a column's icons (see --gc in ontop.css)
  columns: [
    {
      title: 'Your websites',
      tone: 'green',
      icon: 'Globe',
      items: [
        { label: 'One async ad tag', icon: 'Code2' },
        { label: 'Your placements', icon: 'LayoutGrid' },
        { label: 'Site verification', icon: 'ShieldCheck' },
        { label: 'Earnings, payouts', icon: 'Wallet' },
      ],
    },
    {
      title: 'Ad formats',
      tone: 'lilac',
      icon: 'Layers',
      items: [
        { label: 'Native', icon: 'Newspaper' },
        { label: 'Display', icon: 'RectangleHorizontal' },
        { label: 'Video', icon: 'Play' },
        { label: 'Banner', icon: 'PanelTop' },
        { label: 'Popunder', icon: 'AppWindow' },
        { label: 'Push', icon: 'Bell' },
        { label: 'Social bar', icon: 'MessageSquare' },
      ],
    },
    {
      title: 'Creatives and checks',
      tone: 'olive',
      icon: 'Image',
      items: [
        { label: 'Creative variants', icon: 'Copy' },
        { label: 'Size check', icon: 'Ruler' },
        { label: 'Format check', icon: 'Shapes' },
        { label: 'Policy check', icon: 'ShieldCheck' },
        { label: 'Landing page check', icon: 'Link2' },
      ],
    },
    {
      title: 'Tracking and reports',
      tone: 'coral',
      icon: 'LineChart',
      items: [
        { label: 'Postback URL', icon: 'Link2' },
        { label: 'Conversions', icon: 'Target' },
        { label: 'Clicks and CTR', icon: 'BarChart3' },
        { label: 'Campaign spend', icon: 'IndianRupee' },
        { label: 'CSV export', icon: 'FileDown' },
      ],
    },
    {
      title: 'Wallet and payouts',
      tone: 'ink',
      icon: 'CreditCard',
      items: [
        { label: 'UPI', icon: 'Smartphone' },
        { label: 'Card', icon: 'CreditCard' },
        { label: 'Net banking', icon: 'Landmark' },
        { label: 'Bank transfer', icon: 'Building2' },
      ],
    },
  ],
}
