import type { ReactNode } from 'react'
import { authAside } from '@/data/site'
import { AuthAside } from '@/components/site/AuthAside'

type Mode = 'login' | 'signup' | 'forgot' | 'reset'

/** Password pages in the site's look: the form on paper, the studio beside it. */
export function AuthLayout({ children, mode = 'login' }: { children: ReactNode; mode?: Mode }) {
  return (
    <div className="manager rv-auth">
      <main>
        <div className="rv-auth__form">{children}</div>
        <p className="rv-auth__note">{authAside.note}</p>
      </main>
      <AuthAside title={authAside[mode].title} points={authAside.points} />
    </div>
  )
}
