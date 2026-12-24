'use client'

import Link from 'next/link'
import '@/features/advertiser/manager.css'

export default function ErrorPage({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <main className="manager rv-lost">
      <div>
        <h1>
          That did not load. <span>Nothing was lost.</span>
        </h1>
        <p>Try once more, or go back to the home page. No changes were sent anywhere.</p>
        <p className="rv-lost__go">
          <button type="button" onClick={reset} className="am-btn am-primary">
            Try again
          </button>
          <Link href="/" className="am-btn">
            Go to the home page
          </Link>
        </p>
      </div>
    </main>
  )
}
