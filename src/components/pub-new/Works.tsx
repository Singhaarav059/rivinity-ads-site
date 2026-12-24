'use client'

import { useRef, useState } from 'react'
import Link from 'next/link'
import { ArrowRight, Code2, Globe, IndianRupee } from 'lucide-react'
import { works, TONES, SAMPLE } from './data'
import { clamp, isReduced, useHeld } from '../adv-new/held'
import { useNarrow } from './narrow'

const ICON = { globe: Globe, code: Code2, rupee: IndianRupee }
// slot n of the page fills at these points of the scroll (the reference's message beats)
const BEATS = [0.16, 0.3, 0.44, 0.56]
const easeInOutCubic = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2)

/** Phone status bar, as on the reference phones. */
function Status() {
  return (
    <div className="ph-status" aria-hidden>
      <span>10:03</span>
      <span className="ph-status-r">
        <svg viewBox="0 0 18 12" width="1.3em" height="0.9em">
          <rect x="0" y="8" width="3" height="4" rx="0.8" fill="currentColor" />
          <rect x="5" y="5.5" width="3" height="6.5" rx="0.8" fill="currentColor" />
          <rect x="10" y="3" width="3" height="9" rx="0.8" fill="currentColor" />
          <rect x="15" y="0" width="3" height="12" rx="0.8" fill="currentColor" />
        </svg>
        <svg viewBox="0 0 26 12" width="1.9em" height="0.9em">
          <rect x="0.5" y="0.5" width="22" height="11" rx="3" fill="none" stroke="currentColor" opacity="0.5" />
          <rect x="2.5" y="2.5" width="16" height="7" rx="1.6" fill="currentColor" />
          <rect x="23.5" y="4" width="2" height="4" rx="1" fill="currentColor" opacity="0.5" />
        </svg>
      </span>
    </div>
  )
}

/** Left phone: the publisher's site in a mobile browser, its four ad slots filling one by one as the tag loads. */
function Page({ n }: { n: number }) {
  return (
    <div className="ph ph-site" role="img" aria-label={`${works.page.domain} on a phone, with ${works.page.slots.join(', ')} placements`}>
      <div className="ph-screen" aria-hidden>
        <Status />
        <div className="ph-url">
          <span>{works.page.domain}</span>
        </div>
        <div className="pn-page-body">
          {works.page.slots.map((s, i) => (
            <div key={s} className={`pn-slot pn-slot-${i}`} data-on={n > i ? '' : undefined} style={{ ['--tone' as string]: TONES[i] }}>
              <span>{s}</span>
            </div>
          ))}
          {[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((k) => (
            <p key={k} className={`pn-line pn-line-${k}`} />
          ))}
        </div>
      </div>
    </div>
  )
}

/** Right phone: the publisher console as an app (sample console data). */
function Console() {
  const c = works.console
  return (
    <div className="ph ph-app" role="img" aria-label={`Publisher console on a phone, sample data: ${c.title} ${c.balance}`}>
      <div className="ph-screen" aria-hidden>
        <Status />
        <div className="ph-app-head">
          <span className="ph-app-mark">RivinityADS</span>
          <span className="ph-app-me">Publisher</span>
        </div>
        <p className="ph-app-title">{c.title}</p>
        <p className="ph-app-big">{c.balance}</p>
        <div className="ph-app-tabs">
          {c.stats.map((st, i) => (
            <span key={st.label} data-on={i === 0 ? '' : undefined}>
              {st.label} <b>{st.value}</b>
            </span>
          ))}
        </div>
        <div className="ph-app-list">
          {c.rows.map((r) => (
            <div key={r.k} className="ph-card">
              <span className="ph-card-k">{r.k}</span>
              <span className="ph-card-v">{r.v}</span>
              <span className="ph-card-foot">
                <span className="ph-chip">{r.act}</span>
              </span>
            </div>
          ))}
        </div>
        <div className="ph-app-bar">
          {c.bar.map((b, i) => (
            <span key={b} data-on={i === 1 ? '' : undefined}>
              {b}
            </span>
          ))}
        </div>
      </div>
    </div>
  )
}

/**
 * 1. Hero, copied from decignal's "Works where you work": the points light up
 * in turn while the page's slots fill, then the console card slides out from
 * behind the page (cubic in-out over 60–76% of the hold).
 */
export function Works() {
  const sec = useRef<HTMLElement>(null)
  const figs = useRef<HTMLDivElement>(null)
  const [n, setN] = useState(0)
  const [o, setO] = useState(-1)
  const lastS = useRef(-1)
  // same breakpoint as the CSS: stacked and static below it, so no slide-out there
  const narrow = useNarrow()
  useHeld(sec, (p) => {
    const wide = !narrow
    const r = isReduced() ? 1 : wide ? p : clamp(1.2 * p)
    const k = BEATS.filter((b) => r > b).length
    setN(k)
    setO(r < 0.1 ? 0 : k < 3 ? 1 : 2)
    const s = wide && !isReduced() ? easeInOutCubic(clamp((r - 0.6) / 0.16)) : 1
    if (Math.abs(s - lastS.current) > 5e-4) {
      lastS.current = s
      figs.current?.style.setProperty('--s', s.toFixed(4))
    }
  })

  return (
    <section ref={sec} className="pn-ww" aria-labelledby="pn-ww-h">
      <div className="pn-ww-stage">
        <div className="pn-ww-copy">
          <h1 id="pn-ww-h" className="pn-h2">
            <span>{works.lines[0]}</span> <span>{works.lines[1]}</span>
          </h1>
          <p className="pn-ww-line">{works.line}</p>
          <ul className="pn-ww-points">
            {works.points.map((pt, i) => {
              const Icon = ICON[pt.icon]
              return (
                <li key={pt.k} data-on={o < 0 || i <= o ? '' : undefined} data-now={i === o ? '' : undefined}>
                  <span className="pn-logo" style={{ ['--tone' as string]: TONES[i] }} aria-hidden>
                    <Icon size={18} />
                  </span>
                  <span>
                    <b>{pt.k}</b> {pt.v}
                  </span>
                </li>
              )
            })}
          </ul>
          <div className="pn-ww-ctas">
            <Link className="an-btn" href={works.primary.href}>
              {works.primary.label} <ArrowRight size={16} aria-hidden />
            </Link>
            <Link className="an-link" href={works.secondary.href}>
              {works.secondary.label} <ArrowRight size={15} aria-hidden />
            </Link>
          </div>
        </div>
        <div ref={figs} className="pn-ww-phones">
          <figure className="pn-ww-a">
            <Page n={n} />
            <figcaption>
              <span className="pn-logo pn-logo-s" style={{ ['--tone' as string]: TONES[0] }} aria-hidden>
                <Globe size={14} />
              </span>
              <span>
                <b>{works.pageCap.k}</b> {works.pageCap.v}
              </span>
            </figcaption>
          </figure>
          <figure className="pn-ww-b">
            <Console />
            <figcaption>
              <span className="pn-logo pn-logo-s" style={{ ['--tone' as string]: TONES[2] }} aria-hidden>
                <IndianRupee size={14} />
              </span>
              <span>
                <b>{works.consoleCap.k}</b> {works.consoleCap.v} <em className="pn-sample">{SAMPLE}.</em>
              </span>
            </figcaption>
          </figure>
        </div>
      </div>
    </section>
  )
}
