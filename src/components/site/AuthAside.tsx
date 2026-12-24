import Link from 'next/link'

/** The picture beside the password pages: the studio billboard, with the page's own two lines on it. */
export function AuthAside({ title, points }: { title: string[]; points: string[] }) {
  return (
    <aside className="rv-side">
      <Link href="/" className="rv-side__home">
        Back to home
      </Link>
      <div className="rv-side__card">
        <h2>
          {title[0]} <span>{title[1]}</span>
        </h2>
        <ul>
          {points.map((p) => (
            <li key={p}>{p}</li>
          ))}
        </ul>
      </div>
    </aside>
  )
}
