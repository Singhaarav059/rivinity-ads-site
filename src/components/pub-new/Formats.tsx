'use client'

import { useLayoutEffect, useRef, useState, type CSSProperties } from 'react'
import Link from 'next/link'
import { ArrowRight } from 'lucide-react'
import { formats, type FormatKind } from './data'
import { inkOn } from '../adv-new/data'
import { clamp, isReduced, useHeld, useWake } from '../adv-new/held'
import { useNarrow } from './narrow'

/** Hold and wipe lengths in viewports, from the section's height (the reference's own formula). */
function spans(el: HTMLElement, m: number) {
  const e = Math.max(0.3, (el.offsetHeight / window.innerHeight - 2) / (0.55 * m + (m - 1) * 0.35))
  return { N: 0.55 * e, A: 0.35 * e }
}

/** A wide drawn web page with one format placed on it, in the format's colour. */
function Scene({ kind }: { kind: FormatKind }) {
  return (
    <div className={`pn-scn pn-scn--${kind}`} aria-hidden>
      {kind === 'popunder' && <div className="pn-scn-win pn-scn-under" />}
      <div className="pn-scn-win">
        <div className="pn-scn-bar">
          <i />
          <i />
          <i />
        </div>
        <div className="pn-scn-page">
          {kind === 'banner' && <div className="pn-scn-ad pn-scn-banner">Banner</div>}
          <div className="pn-scn-cols">
            <div className="pn-scn-main">
              <p className="pn-scn-h" />
              {[0, 1, 2, 3, 4].map((k) => (
                <p key={k} className="pn-scn-t" />
              ))}
              <div className="pn-scn-pic" />
              {[0, 1, 2].map((k) => (
                <p key={k} className="pn-scn-t" />
              ))}
            </div>
            <div className="pn-scn-feed">
              {[0, 1, 2].map((k) =>
                kind === 'native' && k === 1 ? (
                  <div key={k} className="pn-scn-ad pn-scn-native">
                    <span />
                    Native
                  </div>
                ) : (
                  <div key={k} className="pn-scn-card">
                    <span />
                    <p className="pn-scn-t" />
                  </div>
                ),
              )}
            </div>
          </div>
        </div>
        {kind === 'push' && (
          <div className="pn-scn-ad pn-scn-push">
            <b>Push Notification</b>
            <span />
          </div>
        )}
        {kind === 'social' && <div className="pn-scn-ad pn-scn-social">Social Bar</div>}
      </div>
    </div>
  )
}

/**
 * 3. Copied from decignal's "Six applications to look at first": each format
 * holds, then the next scene wipes in from the right behind a white edge; at
 * 74% the card rolls to the next format and the deck behind it turns.
 */
export function Formats() {
  const sec = useRef<HTMLElement>(null)
  const pics = useRef<(HTMLDivElement | null)[]>([])
  const [at, setAt] = useState(0)
  const m = formats.items.length
  // phones: the section is not pinned, so the legend switches the card directly
  const narrow = useNarrow()
  // the section is ~5 screens tall, so a small share of it means the stage is fully in view
  useWake(sec, 0.05)
  useHeld(sec, (p) => {
    const el = sec.current
    if (!el || narrow) return
    // progress in viewports since the stage pinned, as the reference measures it
    const v = p * (el.offsetHeight / window.innerHeight - 1)
    const { N, A } = spans(el, m)
    let cur = 0
    for (let k = 1; k < m; k++) {
      const raw = clamp((v - (k * N + (k - 1) * A)) / A)
      // reduced motion: the scene swaps instead of wiping
      const w = isReduced() ? +(raw >= 0.74) : raw
      const pic = pics.current[k]
      if (pic) {
        pic.style.setProperty('--w', w.toFixed(4))
        pic.style.setProperty('--edge', w > 0 && w < 1 ? '1' : '0')
      }
      if (w >= 0.74) cur = k
    }
    setAt(cur)
  })

  // scroll to a format's hold when its legend button is pressed
  const go = (k: number) => {
    const el = sec.current
    if (!el) return
    if (narrow) {
      setAt(k)
      return
    }
    const { N, A } = spans(el, m)
    const top = el.getBoundingClientRect().top + window.scrollY + window.innerHeight * (k * (N + A) + 0.5 * N)
    if (window.__lenis) window.__lenis.scrollTo(top, { immediate: isReduced() })
    else window.scrollTo({ top, behavior: isReduced() ? 'auto' : 'smooth' })
  }

  // the deck behind the card is as tall as the card, as in the reference
  const card = useRef<HTMLElement>(null)
  const deck = useRef<HTMLOListElement>(null)
  useLayoutEffect(() => {
    const c = card.current
    if (!c) return
    const fit = () => {
      if (deck.current) deck.current.style.height = `${c.offsetHeight}px`
    }
    fit()
    // fonts and resizes change the card's height too
    const ro = new ResizeObserver(fit)
    ro.observe(c)
    return () => ro.disconnect()
  }, [at])

  const f = formats.items[at]
  const tone = { '--tone': f.tone, '--tone-on': inkOn(f.tone) } as CSSProperties

  return (
    <section ref={sec} className="pn-work" aria-labelledby="pn-work-h" data-wait="">
      <div className="pn-work-stage">
        <header className="pn-work-head">
          <div>
            <h2 id="pn-work-h" className="pn-work-title">
              <span>{formats.lines[0]}</span> <span>{formats.lines[1]}</span>
            </h2>
            <p className="pn-work-note">{formats.note}</p>
          </div>
          <div className="pn-work-side">
            <ol className="pn-work-codes">
              {formats.items.map((it, k) => (
                <li key={it.id}>
                  <button type="button" aria-current={k === at ? 'step' : undefined} onClick={() => go(k)} style={{ '--tone': it.tone } as CSSProperties}>
                    {it.name}
                  </button>
                </li>
              ))}
            </ol>
            <Link href={formats.all.href} className="an-btn">
              {formats.all.label} <ArrowRight size={16} aria-hidden />
            </Link>
          </div>
        </header>
        <div className="pn-work-view">
          {formats.items.map((it, k) => (
            <div
              key={it.id}
              ref={(el) => {
                pics.current[k] = el
              }}
              className="pn-work-pic"
              style={{ zIndex: k + 1 }}
            >
              <div className="pn-work-pic-in">
                <Scene kind={it.id} />
              </div>
            </div>
          ))}
          <ol ref={deck} className="pn-work-deck" aria-hidden>
            {formats.items.map((it, k) => (
              <li key={it.id} style={{ '--tone': it.tone, '--tone-on': inkOn(it.tone), '--k': k - at } as CSSProperties}>
                <b>{it.letter}</b>
              </li>
            ))}
          </ol>
          <article ref={card} className="pn-work-card" style={tone}>
            <div key={f.id} className="pn-work-roll">
              <p className="pn-work-id">
                <b className="pn-work-letter" aria-hidden>
                  {f.letter}
                </b>
                <span>{f.bestFor}</span>
              </p>
              <h3 className="pn-work-name">{f.name}</h3>
              <dl className="pn-work-fields">
                <div>
                  <dt>{formats.labels.is}</dt>
                  <dd>{f.description}</dd>
                </div>
                <div>
                  <dt>{formats.labels.where}</dt>
                  <dd>{f.where}</dd>
                </div>
              </dl>
            </div>
            <Link href={formats.all.href} className="pn-work-open">
              {formats.all.label} <ArrowRight size={16} aria-hidden />
            </Link>
          </article>
        </div>
      </div>
    </section>
  )
}
