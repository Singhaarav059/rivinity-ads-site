'use client'

import { useRef, useState, type CSSProperties } from 'react'
import Link from 'next/link'
import { ArrowUpRight } from 'lucide-react'
import { records } from './data'
import { clamp, isReduced, useHeld } from '../adv-new/held'
import { useNarrow } from './narrow'

// the reference's rotation jitter, one value per sheet
const JITTER = [-1.4, 0.9, -0.5, 1.2, -0.9, 0.4, -1.1, 0.7, -0.3, 1.4, -0.7, 0.5]
// sheet in group k, column c: the first group lies flat; later ones fly in from below
const fly = (d: number, k: number, c: number) => (k === 0 ? 1 : clamp((d - (k - 0.62) - 0.08 * c) / 0.45))

/**
 * 5. Copied from decignal's "The records your teams already handle": one
 * pile per console group; each new group's sheets fly up from below, tilted,
 * and settle on the pile while the index rail fills.
 */
export function Records() {
  const sec = useRef<HTMLElement>(null)
  const [cur, setCur] = useState(0)
  const n = records.groups.length
  // phones show every sheet stacked, so none is hidden or skipped there
  const narrow = useNarrow()
  useHeld(sec, (p) => {
    const el = sec.current
    if (!el) return
    const d = p * (n - 0.5)
    el.style.setProperty('--v', d.toFixed(4))
    let c = 0
    el.querySelectorAll<HTMLElement>('[data-sheet]').forEach((s) => {
      const k = Number(s.dataset.k)
      const col = Number(s.dataset.c)
      const f = isReduced() ? +(d >= k - 0.3) : fly(d, k, col)
      s.style.setProperty('--f', f.toFixed(4))
      if (col === 0 && f > 0.5) c = Math.max(c, k)
    })
    setCur(c)
  })

  const go = (k: number) => {
    const el = sec.current
    if (!el) return
    const span = el.offsetHeight - window.innerHeight
    const top = el.getBoundingClientRect().top + window.scrollY + ((k + 0.2) / (n - 0.5)) * span
    if (window.__lenis) window.__lenis.scrollTo(top, { immediate: isReduced() })
    else window.scrollTo({ top, behavior: isReduced() ? 'auto' : 'smooth' })
  }

  return (
    <section ref={sec} className="pn-reads-held" style={{ '--n': n } as CSSProperties} aria-labelledby="pn-reads-h">
      <div className="pn-reads">
        <div className="pn-reads-head">
          <h2 id="pn-reads-h" className="pn-h2">
            <span>{records.lines[0]}</span> <span>{records.lines[1]}</span>
          </h2>
          <p className="pn-lede">{records.lede}</p>
          <ol className="pn-pile-index" aria-label="Console groups">
            {records.groups.map((g, k) => (
              <li key={g.name} data-on={k === cur ? '' : undefined} data-past={k < cur ? '' : undefined} style={{ '--tone': g.tone } as CSSProperties}>
                <button type="button" aria-current={k === cur ? 'true' : undefined} onClick={() => go(k)}>
                  <i aria-hidden />
                  {g.name}
                </button>
              </li>
            ))}
          </ol>
          <p className="pn-reads-note">{records.note}</p>
        </div>
        <div className="pn-pile">
          {records.groups.map((g, k) =>
            g.docs.map((doc, c) => (
                <article
                  key={`${g.name}-${doc.title}`}
                  className="pn-doc"
                  data-sheet=""
                  data-k={k}
                  data-c={c}
                  aria-hidden={!narrow && k !== cur}
                  style={{ '--tone': g.tone, '--k': cur - k, '--c': c, '--r': JITTER[(k * 3 + c) % JITTER.length], '--f': k === 0 ? 1 : 0 } as CSSProperties}
                >
                  <header>
                    <h3>{doc.title}</h3>
                    <p>{doc.sub}</p>
                  </header>
                  <p className="pn-doc-fig">
                    <b>{doc.fig}</b>
                    {doc.unit && <span>{doc.unit}</span>}
                  </p>
                  {doc.cap && <p className="pn-doc-cap">{doc.cap}</p>}
                  <dl>
                    {doc.rows.map(([dt, dd, risk]) => (
                      <div key={dt} data-risk={risk ? '' : undefined}>
                        <dt>{dt}</dt>
                        <dd>{dd}</dd>
                      </div>
                    ))}
                  </dl>
                  <footer>
                    <span>In the console</span>
                    {doc.used.map((u) => (
                      <Link key={u.label} href={u.href} tabIndex={k === cur || narrow ? undefined : -1}>
                        {u.label} <ArrowUpRight size={14} aria-hidden />
                      </Link>
                    ))}
                  </footer>
                </article>
            )),
          )}
        </div>
      </div>
    </section>
  )
}
