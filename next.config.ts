import type { NextConfig } from 'next'

// The public pages are built by site/pages.py into public/site/*.html and answer at clean addresses.
// The consoles, the ad tester, sign-in and support are the app in src/.
const pages = [
  'campaign-posting', 'targeting', 'preflight', 'campaign-reports', 'websites', 'placements', 'statistics', 'earnings', 'campaign-review', 'live-delivery', 'wallet', 'conversions',
  'tools', 'advertisers', 'publishers', 'ad-formats', 'consoles', 'features', 'live-board', 'connects', 'about', 'contact',
]

const nextConfig: NextConfig = {
  async rewrites() {
    return {
      beforeFiles: [{ source: '/', destination: '/site/index.html' }, ...pages.map((p) => ({ source: `/${p}`, destination: `/site/${p}.html` }))],
      afterFiles: [],
      fallback: [],
    }
  },
  // earlier versions of the home page
  async redirects() {
    return ['classic', 'hero-test', 'home-preview'].map((p) => ({ source: `/${p}`, destination: '/', permanent: false }))
  },
}

export default nextConfig
