'use client'

import { useRef, useState, type CSSProperties, type ReactNode } from 'react'
import Link from 'next/link'
import { ArrowRight, Check } from 'lucide-react'
import { steps, SAMPLE } from './data'
import { clamp, isReduced, useHeld } from '../adv-new/held'
import { useNarrow } from './narrow'

type Item = (typeof steps.items)[number]

/** One drawn object per step, in place of the reference's 3D desk photographs. */
function Scene({ i }: { i: number }): ReactNode {
  if (i === 0)
    return (
      <div className="pn-obj pn-obj-list">
        <p className="pn-obj-k">Publisher workspace</p>
        <p className="pn-obj-big">
          {steps.checklist.completed} of {steps.checklist.total}
        </p>
        {steps.items.map((s) => (
          <p key={s.key} className="pn-obj-row">
            <i />
            {s.title}
          </p>
        ))}
      </div>
    )
  if (i === 1)
    return (
      <div className="pn-obj pn-obj-site">
        <p className="pn-obj-k">{steps.site.category}</p>
        <p className="pn-obj-big pn-obj-dom">{steps.site.domain}</p>
        <p className="pn-obj-row">
          <span>Status</span>
          <b data-warn={steps.site.status !== 'Verified' ? '' : undefined}>{steps.site.status}</b>
        </p>
        <p className="pn-obj-row">
          <span>Added</span>
          <b>{steps.site.addedDate}</b>
        </p>
      </div>
    )
  if (i === 2)
    return (
      <div className="pn-obj pn-obj-code">
        <p className="pn-obj-k">Ad code</p>
        <code>{steps.snippet}</code>
      </div>
    )
  return (
    <div className="pn-obj pn-obj-pay">
      <p className="pn-obj-k">Balance</p>
      <p className="pn-obj-big">{steps.balance}</p>
      <p className="pn-obj-chips">
        {steps.methods.map((m) => (
          <span key={m}>
            <Check size={13} aria-hidden /> {m}
          </span>
        ))}
      </p>
    </div>
  )
}

/** A scene panel. `next` is revealed from the right by a transform-only mask (the reference uses clip-path). */
function Desk({ it, i, state }: { it: Item; i: number; state: 'past' | 'on' | 'next' | 'off' }) {
  return (
    <figure className="pn-desk" data-state={state} style={{ '--tone': it.tone } as CSSProperties}>
      <div className="pn-desk-in">
        <div className="pn-desk-room" aria-hidden>
          <Scene i={i} />
          {i !== 2 && <p className="pn-obj-note">{SAMPLE}</p>}
        </div>
        <span className="pn-pin" aria-hidden />
        <span className="pn-hang" aria-hidden>
          <i />
          <span className="pn-tag">
            <small>{it.chip}</small>
            <b>{it.title}</b>
            <span>{it.say}</span>
            <em>
              In the console
              <strong>{it.page}</strong>
            </em>
          </span>
        </span>
      </div>
    </figure>
  )
}

/**
 * 2. Copied from decignal's "Three workflows to start with": one step per
 * slice of the hold; in the last 18% of each slice the next scene wipes in
 * from the right, and its tag swings on its pin.
 */
export function Steps() {
  const hold = useRef<HTMLDivElement>(null)
  const desks = useRef<HTMLDivElement>(null)
  const [c, setC] = useState(0)
  const n = steps.items.length
  const narrow = useNarrow()
  useHeld(hold, (p) => {
    const s = Math.min(n - 1e-4, p * n)
    const k = Math.floor(s)
    setC(k)
    // reduced motion: the next scene does not scrub in, it simply takes over at the step
    const x = k >= n - 1 || isReduced() ? 0 : clamp((s % 1 - 0.82) / 0.18)
    // set on the scene panel only, so the per-frame value does not restyle the whole section
    desks.current?.style.setProperty('--x', x.toFixed(4))
  })

  return (
    <section className="pn-dt-sec" aria-labelledby="pn-dt-h">
      <div ref={hold} className="pn-dt-hold">
        <div className="pn-dt-stage">
          <div className="pn-dt">
            <div className="pn-dt-side">
              <div className="pn-dt-head">
                <h2 id="pn-dt-h" className="pn-h2">
                  <span>{steps.lines[0]}</span> <span>{steps.lines[1]}</span>
                </h2>
              </div>
              <ol className="pn-dt-list">
                {steps.items.map((it, i) => (
                  <li key={it.key} data-on={i === c ? '' : undefined} style={{ '--t': it.tone } as CSSProperties}>
                    <small>{it.chip}</small>
                    <strong>{it.title}</strong>
                    <p>{it.say}</p>
                    <Link href={it.href} tabIndex={i === c || narrow ? undefined : -1}>
                      {steps.open} <ArrowRight size={16} aria-hidden />
                    </Link>
                  </li>
                ))}
              </ol>
            </div>
            <div ref={desks} className="pn-dt-desks">
              {steps.items.map((it, i) => (
                <Desk key={it.key} it={it} i={i} state={i < c ? 'past' : i === c ? 'on' : i === c + 1 ? 'next' : 'off'} />
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}
