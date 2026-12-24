'use client'

import { useEffect, useRef, type ReactNode } from 'react'
import { advStack } from '@/data/advertisers'
import { gsap, ScrollTrigger, reduced, Go, Arrow } from '@/components/reel/kit'
import './adv-a.css'

type Card = (typeof advStack.cards)[number]
type Kind = Card['diagram']['kind']

/** Fallback peek (px) when --peek (on .adv-stack__list in adv-a.css) can't be read; matches its default. */
const PEEK = 16

/* ---------- diagrams: chips joined by lines, drawn when the card comes to the front ---------- */

const chipW = (t: string) => Math.round(t.length * 7.4 + 30)

function Chip({ x, y, label, fill = false, d = 0, w }: { x: number; y: number; label: string; fill?: boolean; d?: number; w?: number }) {
  const width = w ?? chipW(label)
  return (
    <g className="adv-dg__rise" style={{ ['--d' as string]: `${d}ms` }}>
      <rect x={x - width / 2} y={y - 17} width={width} height={34} rx={10} className={fill ? 'adv-dg__chip adv-dg__chip--fill' : 'adv-dg__chip'} />
      <text x={x} y={y + 1} className={fill ? 'adv-dg__txt adv-dg__txt--fill' : 'adv-dg__txt'}>
        {label}
      </text>
    </g>
  )
}

function Line({ d, delay = 0, dashed = false }: { d: string; delay?: number; dashed?: boolean }) {
  return <path d={d} pathLength={1} className={dashed ? 'adv-dg__line adv-dg__line--dash' : 'adv-dg__line'} style={{ ['--d' as string]: `${delay}ms` }} />
}

function Tick({ x, y, d = 0 }: { x: number; y: number; d?: number }) {
  return (
    <g className="adv-dg__rise" style={{ ['--d' as string]: `${d}ms` }}>
      <circle cx={x} cy={y} r={9} className="adv-dg__tick" />
      <path d={`M${x - 4} ${y}l3 3 5-6`} className="adv-dg__tick-mark" />
    </g>
  )
}

function Diagram({ kind, labels }: { kind: Kind; labels: readonly string[] }) {
  let body: React.ReactNode = null
  if (kind === 'radius') {
    const [city, radius, budget] = labels
    body = (
      <>
        <circle cx={150} cy={110} r={92} pathLength={1} className="adv-dg__line adv-dg__line--dash adv-dg__ring" style={{ ['--d' as string]: '0ms' }} />
        <circle cx={150} cy={110} r={58} className="adv-dg__area adv-dg__rise" style={{ ['--d' as string]: '120ms' }} />
        <Chip x={150} y={110} label={city} fill d={200} />
        <Line d="M235 75 C 280 60, 300 56, 330 56" delay={380} />
        <Line d="M190 120 C 260 140, 290 164, 330 164" delay={480} />
        <Chip x={330 + chipW(radius) / 2} y={56} label={radius} d={620} />
        <Chip x={330 + chipW(budget) / 2} y={164} label={budget} d={720} />
        <Tick x={330 + chipW(budget) + 18} y={164} d={900} />
      </>
    )
  } else if (kind === 'variants') {
    const [a, b, checks, ready] = labels
    body = (
      <>
        <Chip x={80} y={62} label={a} d={0} />
        <Chip x={80} y={158} label={b} d={100} />
        <Line d="M139 62 C 180 62, 190 110, 226 110" delay={250} />
        <Line d="M139 158 C 180 158, 190 110, 226 110" delay={300} />
        <g className="adv-dg__rise" style={{ ['--d' as string]: '450ms' }}>
          <rect x={226} y={76} width={112} height={68} rx={14} className="adv-dg__chip" />
          <text x={282} y={98} className="adv-dg__txt">
            {checks}
          </text>
          {[0, 1, 2, 3].map((i) => (
            <rect key={i} x={248 + i * 18} y={116} width={14} height={14} rx={4} className="adv-dg__sq" style={{ ['--d' as string]: `${600 + i * 90}ms` }} />
          ))}
        </g>
        <Line d="M338 110 L 384 110" delay={900} />
        <Chip x={384 + chipW(ready) / 2} y={110} label={ready} fill d={1000} />
        <Tick x={384 + chipW(ready) + 18} y={110} d={1150} />
      </>
    )
  } else if (kind === 'funnel') {
    const xs = [86, 260, 434]
    const hs = [96, 60, 30]
    body = (
      <>
        {labels.slice(0, 3).map((l, i) => (
          <g key={l}>
            <rect x={xs[i] - 36} y={206 - hs[i]} width={72} height={hs[i]} rx={10} className="adv-dg__bar adv-dg__grow" style={{ ['--d' as string]: `${500 + i * 140}ms` }} />
            <Chip x={xs[i]} y={50} label={l} fill={i === 0} d={i * 160} w={104} />
          </g>
        ))}
        <Line d="M138 50 L 208 50" delay={220} />
        <Line d="M312 50 L 382 50" delay={380} />
        <path d="M200 44 l8 6 -8 6M374 44 l8 6 -8 6" className="adv-dg__head adv-dg__rise" style={{ ['--d' as string]: '520ms' }} />
        <Tick x={434 + 52 + 4} y={22} d={900} />
      </>
    )
  } else {
    const [c1, c2, c3, csv] = labels
    const ys = [40, 110, 180]
    body = (
      <>
        {[c1, c2, c3].map((c, i) => (
          <g key={c}>
            <Chip x={92} y={ys[i]} label={c} d={i * 110} w={128} />
            <Line d={`M156 ${ys[i]} C 230 ${ys[i]}, 250 110, 318 110`} delay={360 + i * 80} />
          </g>
        ))}
        <g className="adv-dg__rise" style={{ ['--d' as string]: '700ms' }}>
          <path d="M318 70 h66 l22 22 v58 a10 10 0 0 1 -10 10 h-78 a10 10 0 0 1 -10 -10 v-70 a10 10 0 0 1 10 -10z" className="adv-dg__chip adv-dg__chip--fill" />
          <path d="M384 70 v22 h22" className="adv-dg__fold" />
          <text x={355} y={118} className="adv-dg__txt adv-dg__txt--fill">
            {csv}
          </text>
        </g>
        <Tick x={430} y={70} d={950} />
      </>
    )
  }
  return (
    <svg className="adv-dg" viewBox="0 0 520 220" role="img" aria-label={labels.join(', ')}>
      {body}
    </svg>
  )
}

/** Section 1: stacking cards, one per kind of advertiser. */
/**
 * The `data` prop defaults to the Advertisers page content; the home page passes
 * its own. `variant="home"` gives every card a header bar (title and tags) and
 * stacks the cards far enough apart that each covered card keeps its header in view.
 */
export function AudienceStack({
  data: D = advStack,
  variant = 'default',
  visual,
}: {
  data?: typeof advStack
  variant?: 'default' | 'home'
  /** replaces the line diagram on the card's left (the home page shows live widgets) */
  visual?: (card: Card) => ReactNode
} = {}) {
  const home = variant === 'home'
  const list = useRef<HTMLOListElement>(null)

  useEffect(() => {
    const el = list.current
    if (!el) return
    const items = Array.from(el.querySelectorAll<HTMLElement>('.adv-stack__item'))
    if (reduced()) {
      items.forEach((it) => it.setAttribute('data-on', ''))
      return
    }
    // how far each covered card shows above the next (--peek in adv-a.css)
    const peek = () => parseFloat(getComputedStyle(el).getPropertyValue('--peek')) || PEEK
    // Natural (unstuck) top of each card inside the list. Sticky items report their stuck
    // position, so positions are summed from heights instead of read from the items.
    const natTop = (k: number) => {
      const gap = parseFloat(getComputedStyle(el).rowGap) || 0
      let y = 0
      // margins count too: the home deck spaces covered cards with margin-bottom
      for (let j = 0; j < k; j++) y += items[j].offsetHeight + gap + (parseFloat(getComputedStyle(items[j]).marginBottom) || 0)
      return y
    }
    const ctx = gsap.context(() => {
      // the diagram draws when its card reaches the front; scrolling back above it resets it
      items.forEach((it, k) =>
        ScrollTrigger.create({
          trigger: el,
          start: () => `top+=${natTop(k)} 62%`,
          invalidateOnRefresh: true,
          onEnter: () => it.setAttribute('data-on', ''),
          onLeaveBack: () => it.removeAttribute('data-on'),
        }),
      )
    }, el)
    // A covered card sinks a little while the next one slides over it, scrubbed from
    // the moment it sticks to the moment the next one does (desktop only; under 900px
    // the cards are not sticky). Card k sticks once the list's top is at
    // top0 - (natTop(k) - k * peek) on screen; with the home deck's margins those
    // moments are unevenly spaced, so each card gets its own range.
    const mm = gsap.matchMedia()
    mm.add('(min-width: 900px)', () => {
      const top0 = () => parseFloat(getComputedStyle(items[0]).top) || 0
      const sticksAt = (k: number) => top0() - (natTop(k) - k * peek())
      for (let i = 0; i < items.length - 1; i++) {
        const card = items[i].querySelector<HTMLElement>('.adv-stack__card')!
        const shade = items[i].querySelector<HTMLElement>('.adv-stack__shade')!
        const tl = gsap.timeline({
          defaults: { ease: 'none' },
          scrollTrigger: {
            trigger: el,
            start: () => `top top+=${sticksAt(i)}`,
            end: () => `top top+=${sticksAt(i + 1)}`,
            scrub: true,
            invalidateOnRefresh: true,
          },
        })
        tl.to(card, { scale: 0.95 }, 0).to(shade, { opacity: 1 }, 0)
      }
    })
    return () => {
      mm.revert()
      ctx.revert()
    }
  }, [])

  return (
    <section className={`adv-sec adv-stack${home ? ' adv-stack--home' : ''}`} aria-labelledby="adv-stack-h">
      <div className="adv-stack__panel">
        <div className="adv-wrap">
          <header className="adv-head">
            <p className="adv-eyebrow">{D.eyebrow}</p>
            <h2 className="rl-h2" id="adv-stack-h">
              {D.title[0]}
              <br />
              {D.title[1]}
            </h2>
            <p className="adv-lede">{D.body}</p>
          </header>

          <ol className="adv-stack__list" ref={list} style={{ ['--n' as string]: D.cards.length }}>
            {D.cards.map((c, i) => (
              <li key={c.title} className="adv-stack__item" style={{ ['--i' as string]: i }} data-tone={c.tone}>
                <article className="adv-stack__card adv-card">
                  {home ? (
                    <header className="adv-stack__top">
                      <span className="adv-stack__dot" aria-hidden="true" />
                      <h3 className="adv-stack__title">{c.title}</h3>
                      <ul className="adv-stack__chips" aria-label="Covers">
                        {c.tags.split(' · ').map((t) => (
                          <li key={t}>{t}</li>
                        ))}
                      </ul>
                    </header>
                  ) : (
                    <p className="adv-stack__tags">{c.tags}</p>
                  )}
                  <div className="adv-stack__vis">
                    {visual ? visual(c) : <Diagram kind={c.diagram.kind} labels={c.diagram.labels} />}
                  </div>
                  <div className="adv-stack__copy">
                    {!home && <h3 className="adv-stack__title">{c.title}</h3>}
                    <p className="adv-stack__body">{c.body}</p>
                    <div className="adv-stack__ex">
                      <p className="adv-stack__label">{D.examplesLabel}</p>
                      <ul className="adv-stack__pills">
                        {c.examples.map((e) => (
                          <li key={e} className="adv-pill">
                            {e}
                          </li>
                        ))}
                      </ul>
                    </div>
                    <Go href={c.link.href} className="adv-link">
                      {c.link.label}
                      <Arrow />
                    </Go>
                  </div>
                  <span className="adv-stack__shade" aria-hidden="true" />
                </article>
              </li>
            ))}
          </ol>

          <p className="adv-stack__foot">
            {D.foot.text}{' '}
            <Go href={D.foot.link.href} className="adv-link">
              {D.foot.link.label}
              <Arrow />
            </Go>
          </p>
        </div>
      </div>
    </section>
  )
}
