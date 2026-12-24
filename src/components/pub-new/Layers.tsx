'use client'

import { useLayoutEffect, useRef, useState, type CSSProperties } from 'react'
import { Check } from 'lucide-react'
import { parts } from './data'
import { useHeld } from '../adv-new/held'
import { useNarrow } from './narrow'

type Key = (typeof parts.items)[number]['key']

/** What each layer shows: the tag, its placement ID, where it sits on a page, and the test. */
function Face({ k }: { k: Key }) {
  if (k === 'tag')
    return (
      <>
        <p className="pn-fx-k">Script tag</p>
        <code className="pn-fx-code">{parts.snippet}</code>
      </>
    )
  if (k === 'id')
    return (
      <>
        <p className="pn-fx-k">data-placement</p>
        <span className="pn-fx-row">
          <span>{parts.slot.name}</span>
          <b>{parts.slot.format}</b>
        </span>
        <span className="pn-fx-row">
          <span>{parts.slot.website}</span>
          <b>{parts.slot.status}</b>
        </span>
      </>
    )
  if (k === 'spot')
    return (
      <>
        <p className="pn-fx-k">{parts.slot.website}</p>
        <span className="pn-fx-page">
          <i />
          <i data-ad="" />
          <i />
          <i />
        </span>
      </>
    )
  return (
    <>
      <p className="pn-fx-k">Before live traffic</p>
      <span className="pn-fx-ok">
        <Check size={14} aria-hidden /> {parts.slot.name}
      </span>
    </>
  )
}

/**
 * 4. Copied from decignal's "What each component does": an exploded stack,
 * one layer per scroll step from the bottom up; layers above the current one
 * lift away, and a leader line joins each layer to its label.
 */
export function Layers() {
  const sec = useRef<HTMLElement>(null)
  const stage = useRef<HTMLDivElement>(null)
  const lead = useRef<SVGSVGElement>(null)
  const n = parts.items.length
  const [on, setOn] = useState(0)
  const narrow = useNarrow()
  useHeld(sec, (p) => setOn(Math.max(0, Math.min(n - 1, Math.floor(p * n)))))

  // leader lines follow the layers while they move (the reference redraws for 1.1 s)
  useLayoutEffect(() => {
    const st = stage.current
    const svg = lead.current
    // phones hide the leader lines, so there is nothing to draw
    if (!st || !svg || narrow) return
    const draw = () => {
      const box = st.getBoundingClientRect()
      parts.items.forEach((it, i) => {
        const lab = st.querySelector(`[data-lab="${it.key}"]`)?.getBoundingClientRect()
        const anc = st.querySelector(`[data-anc="${it.key}"]`)?.getBoundingClientRect()
        const path = svg.querySelectorAll('path')[i]
        const dot = svg.querySelectorAll('circle')[i]
        if (!lab || !anc || !path || !dot) return
        const x0 = anc.left - box.left
        const y0 = anc.top - box.top
        const x1 = lab.left - box.left - 14
        const y1 = lab.top - box.top + 12
        path.setAttribute('d', `M${x0.toFixed(1)} ${y0.toFixed(1)}L${(x1 - 34).toFixed(1)} ${y1.toFixed(1)}H${x1.toFixed(1)}`)
        dot.setAttribute('cx', x0.toFixed(1))
        dot.setAttribute('cy', y0.toFixed(1))
      })
    }
    let raf = 0
    const until = performance.now() + 1100
    const loop = () => {
      draw()
      if (performance.now() < until) raf = requestAnimationFrame(loop)
      else svg.setAttribute('data-ready', '')
    }
    loop()
    let live = true
    document.fonts?.ready.then(() => live && draw())
    const ro = new ResizeObserver(draw)
    ro.observe(st)
    return () => {
      live = false
      cancelAnimationFrame(raf)
      ro.disconnect()
    }
  }, [on, narrow])

  return (
    <section ref={sec} className="pn-parts-held" style={{ '--n': n } as CSSProperties} aria-labelledby="pn-parts-h">
      <div className="pn-parts">
        <div className="pn-parts-head">
          <h2 id="pn-parts-h" className="pn-h2">
            <span>{parts.lines[0]}</span> <span>{parts.lines[1]}</span>
          </h2>
          <p className="pn-lede">{parts.lede}</p>
        </div>
        <div ref={stage} className="pn-fx-stage">
          <div className="pn-fx-scene" aria-hidden>
            <div className="pn-fx-stack">
              {parts.items.map((it, i) => (
                <div key={it.key} className="pn-fx-ly" data-on={i === on ? '' : undefined} data-up={i > on ? '' : undefined} style={{ '--i': i, '--tone': it.tone } as CSSProperties}>
                  <span className="pn-fx-anc" data-anc={it.key} />
                  <Face k={it.key} />
                </div>
              ))}
            </div>
          </div>
          <svg ref={lead} className="pn-fx-lead" aria-hidden>
            {parts.items.map((it, i) => (
              <path key={it.key} data-on={i === on ? '' : undefined} />
            ))}
            {parts.items.map((it, i) => (
              <circle key={it.key} r={3.5} data-on={i === on ? '' : undefined} style={{ '--tone': it.tone } as CSSProperties} />
            ))}
          </svg>
          <ol className="pn-fx-labs">
            {[...parts.items].reverse().map((it) => {
              const i = parts.items.indexOf(it)
              return (
                <li key={it.key} data-lab={it.key} data-on={i === on ? '' : undefined} style={{ '--tone': it.tone } as CSSProperties}>
                  <b>{it.name}</b>
                  <span>{it.short}</span>
                  {i === on && (
                    <dl>
                      <div>
                        <dt>{parts.labels.where}</dt>
                        <dd>{it.where}</dd>
                      </div>
                    </dl>
                  )}
                </li>
              )
            })}
          </ol>
        </div>
      </div>
    </section>
  )
}
