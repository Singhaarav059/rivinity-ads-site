'use client'

import { useRef, type CSSProperties } from 'react'
import Link from 'next/link'
import { ArrowRight } from 'lucide-react'
import { packs, inkOn } from './data'
import { attr, clamp, isReduced, useHeld, useWake } from './held'

const css = (o: Record<string, string | number>) => o as CSSProperties

/**
 * 1. Hero, copied from decignal's "10 industry packs" fan: one card per
 * report number, fanned 11deg apart round a pin. Scroll turns the fan; the
 * card at the front lifts, turns white and opens its detail.
 */
export function Packs() {
  const sec = useRef<HTMLElement>(null)
  const stage = useRef<HTMLDivElement>(null)
  const active = useRef(-1)
  useWake(stage)
  useHeld(sec, (p) => {
    const lis = sec.current?.querySelectorAll<HTMLLIElement>('.an-fan > li')
    if (!lis) return
    const n = lis.length
    const raw = clamp((p - 0.06) / 0.84) * (n - 1)
    // reduced motion: the fan steps card by card instead of turning
    const t = isReduced() ? Math.round(raw) : raw
    const on = Math.round(t)
    lis.forEach((li, i) => {
      const d = i - t
      li.style.setProperty('--d', d.toFixed(4))
      attr(li, 'data-far', Math.abs(d) > 5.4)
    })
    if (on !== active.current) {
      active.current = on
      lis.forEach((li, i) => {
        attr(li, 'data-on', i === on)
        li.style.zIndex = String(20 - Math.abs(i - on))
      })
    }
  })

  return (
    <section ref={sec} className="an-t" style={css({ '--h': '300svh' })} aria-labelledby="an-packs-h">
      <div ref={stage} className="an-st an-deck" data-wait="">
        <div className="an-deck-copy">
          <h1 id="an-packs-h" className="an-up">
            {packs.lines[0]} <span>{packs.lines[1]}</span>
          </h1>
          <p className="an-up" style={css({ '--k': 1 })}>
            {packs.body}
          </p>
          <Link className="an-link an-up" style={css({ '--k': 2 })} href={packs.link.href}>
            {packs.link.label} <ArrowRight size={15} aria-hidden />
          </Link>
        </div>
        <div className="an-fan-box">
          <ol className="an-fan" aria-label="Numbers in every campaign report (illustrative campaign)">
            {packs.cards.map((c, i) => (
              <li
                key={c.key}
                data-on={i === 0 ? '' : undefined}
                data-far={i > 5 ? '' : undefined}
                style={css({ '--i': i, '--d': i, '--c': c.color, '--on-c': inkOn(c.color), '--fit': Math.min(1, 5.2 / c.value.length), zIndex: 20 - i })}
              >
                <div className="an-fan-card">
                  <strong>{c.title}</strong>
                  <b>{c.value}</b>
                  <span className="an-fan-in">{c.sub}</span>
                  <ul className="an-fan-apps">
                    {c.list.map((l, k) => (
                      <li key={k}>{l}</li>
                    ))}
                  </ul>
                </div>
              </li>
            ))}
          </ol>
          <span className="an-fan-pin" aria-hidden />
        </div>
      </div>
    </section>
  )
}
