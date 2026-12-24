'use client'

import { useEffect, useLayoutEffect, useRef, useState, type CSSProperties } from 'react'
import Link from 'next/link'
import { ArrowRight } from 'lucide-react'
import { faq } from './data'
import { isReduced } from './held'

const EASE = 'cubic-bezier(.2,.8,.2,1)'

/**
 * 5. Copied from decignal's "Questions before we start" binder rack. Each
 * question is a binder on a shelf; opening one swells it into a page. The
 * reference animates the page's width; here the swell and the binders
 * sliding aside are transform-only (FLIP), so no layout runs per frame.
 */
export function Rack() {
  const sec = useRef<HTMLElement>(null)
  const [open, setOpen] = useState(0)
  const before = useRef<Map<string, DOMRect> | null>(null)
  // a binder button unmounts when it opens, so focus moves to the new page
  const refocus = useRef(false)

  // binders drop onto the shelf when the rack comes into view
  useEffect(() => {
    const el = sec.current
    if (!el) return
    let done = 0
    const io = new IntersectionObserver(
      ([e]) => {
        if (!e.isIntersecting) return
        el.setAttribute('data-in', '')
        delete el.dataset.wait
        io.disconnect()
        // after the last binder lands (0.52 s + 60 ms stagger), hover gets its own timing back
        done = window.setTimeout(() => el.removeAttribute('data-in'), 520 + faq.items.length * 60 + 100)
      },
      { threshold: 0.3 },
    )
    io.observe(el)
    return () => {
      io.disconnect()
      clearTimeout(done)
    }
  }, [])

  const pick = (i: number, fromBinder = false) => {
    if (i === open) return
    refocus.current = fromBinder
    const m = new Map<string, DOMRect>()
    sec.current?.querySelectorAll<HTMLElement>('[data-flip]').forEach((n) => m.set(n.dataset.flip!, n.getBoundingClientRect()))
    before.current = m
    setOpen(i)
  }

  // FLIP: every binder starts where it was and glides to its new place
  useLayoutEffect(() => {
    const prev = before.current
    before.current = null
    if (refocus.current) {
      refocus.current = false
      sec.current?.querySelector<HTMLElement>('.an-frk-open h3')?.focus({ preventScroll: true })
    }
    if (!prev || isReduced()) return
    sec.current?.querySelectorAll<HTMLElement>('[data-flip]').forEach((n) => {
      const was = prev.get(n.dataset.flip!)
      if (!was) return
      const now = n.getBoundingClientRect()
      if (n.classList.contains('an-frk-open')) {
        n.animate([{ transform: `translateX(${was.left - now.left}px) scaleX(${(was.width / now.width).toFixed(4)})` }, { transform: 'none' }], { duration: 420, easing: EASE })
        n.querySelector('.an-frk-pg')?.animate([{ opacity: 0 }, { opacity: 0, offset: 0.35 }, { opacity: 1 }], { duration: 420, easing: 'ease-out' })
      } else if (Math.abs(was.left - now.left) > 0.5) {
        n.animate([{ transform: `translateX(${was.left - now.left}px)` }, { transform: 'none' }], { duration: 420, easing: EASE })
      }
    })
  }, [open])

  const cur = faq.items[open]
  return (
    <section ref={sec} className="an-frk" aria-labelledby="an-faq-h" data-wait="">
      <div className="an-frk-side">
        <h2 id="an-faq-h">
          {faq.lines[0]} <span>{faq.lines[1]}</span>
        </h2>
        <ol className="an-frk-idx">
          {faq.items.map((f, i) => (
            <li key={f.q} className={`k${f.g}`}>
              <button type="button" aria-pressed={i === open} onClick={() => pick(i)}>
                <i aria-hidden />
                <span>{f.short}</span>
                {i === open && <ArrowRight size={14} aria-hidden />}
              </button>
            </li>
          ))}
        </ol>
        <p className="an-frk-help">
          {faq.help}
          <Link href={faq.helpLink.href}>
            {faq.helpLink.label} <ArrowRight size={14} aria-hidden />
          </Link>
        </p>
      </div>
      <div className="an-frk-rack">
        <div className="an-frk-shelf" aria-hidden />
        <div className="an-frk-row">
          <span className="an-frk-end" aria-hidden />
          {faq.groups.map((name, g) => (
            <div key={name} className={`an-frk-grp k${g}`}>
              {faq.items.map((f, i) =>
                f.g !== g ? null : i === open ? (
                  <article key={f.q} id="an-frk-page" className="an-frk-open" data-flip={i} style={{ '--i': i } as CSSProperties}>
                    <span className="an-frk-spine" aria-hidden />
                    <div className="an-frk-pg">
                      <div className="an-frk-tp">
                        <span>{name}</span>
                        <span>{f.short}</span>
                      </div>
                      <h3 tabIndex={-1}>{cur.q}</h3>
                      <p>{cur.a}</p>
                      <Link className="an-frk-src" href={faq.helpLink.href}>
                        <span>{faq.help.split('?')[0]}?</span>
                        <span>
                          {faq.helpLink.label} <ArrowRight size={14} aria-hidden />
                        </span>
                      </Link>
                    </div>
                  </article>
                ) : (
                    <button key={f.q} type="button" className="an-frk-file" data-flip={i} style={{ '--i': i } as CSSProperties} aria-expanded={false} aria-controls="an-frk-page" onClick={() => pick(i, true)}>
                      <span className="an-frk-win">
                        <span>{f.short}</span>
                      </span>
                      <span className="an-frk-ring" aria-hidden />
                      <span className="an-sr">{f.q}</span>
                    </button>
                ),
              )}
              <span className="an-frk-plate" aria-hidden>
                {name}
              </span>
            </div>
          ))}
          <span className="an-frk-end" aria-hidden />
        </div>
      </div>
    </section>
  )
}
