import Link from 'next/link'
import '@/features/advertiser/manager.css'

export default function NotFound() {
  return (
    <main className="manager rv-lost">
      <div>
        <h1>
          This slot is empty. <span>No page fits this address.</span>
        </h1>
        <p>The address may be mistyped, or the page has moved. The rest of the exchange is still open.</p>
        <p className="rv-lost__go">
          <Link href="/" className="am-btn am-primary">
            Go to the home page
          </Link>
          <Link href="/tools" className="am-btn">
            See all tools
          </Link>
        </p>
      </div>
    </main>
  )
}
