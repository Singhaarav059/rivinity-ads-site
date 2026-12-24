'use client'

import { useEffect, useLayoutEffect, useRef, useState, type CSSProperties } from 'react'
import Link from 'next/link'
import { ArrowRight } from 'lucide-react'
import { cases, CASE_TONES } from './data'
import { clamp, useHeld } from './held'

type Item = (typeof cases.items)[number]
type Wire = { d: string; g: number; i: number }
const css = (o: Record<string, string | number>) => o as CSSProperties

/** One example: the pre-flight sheet, wires from each check to its result, and the result cards. */
function Example({ ex, a, on }: { ex: Item; a: number; on: boolean }) {
  const root = useRef<HTMLDivElement>(null)
  const [wires, setWires] = useState<{ w: number; h: number; list: Wire[] }>({ w: 0, h: 0, list: [] })
  const flat = ex.variants.flat()

  // wires run from each check square to its result card, redrawn on resize
  useLayoutEffect(() => {
    const el = root.current
    if (!el) return
    const draw = () => {
      const svg = el.querySelector('.an-cf-wires')
      if (!svg) return
      const box = svg.getBoundingClientRect()
      if (!box.width) return
      const dst = Array.from(el.querySelectorAll('[data-dst]')).map((d) => d.getBoundingClientRect())
      const seen = new Map<number, number>()
      const srcs = Array.from(el.querySelectorAll<HTMLElement>('[data-src]'))
      const list = srcs.map((s, k) => {
        const g = Number(s.dataset.src)
        const r = s.getBoundingClientRect()
        const c = dst[g]
        const h = seen.get(g) ?? 0
        seen.set(g, h + 1)
        const y0 = r.top + r.height / 2 - box.top
        const y1 = c.top + c.height / 2 - box.top + ((h % 5) - 2) * 3
        const x = box.width
        return { d: `M0 ${y0.toFixed(1)}C${(x / 2).toFixed(1)} ${y0.toFixed(1)} ${(x / 2).toFixed(1)} ${y1.toFixed(1)} ${x.toFixed(1)} ${y1.toFixed(1)}`, g, i: k / Math.max(1, srcs.length) }
      })
      setWires({ w: box.width, h: box.height, list })
    }
    draw()
    // web fonts can move the rows after first paint without resizing the example
    let live = true
    document.fonts?.ready.then(() => live && draw())
    const ro = new ResizeObserver(draw)
    ro.observe(el)
    return () => {
      live = false
      ro.disconnect()
    }
  }, [])

  // a result card wakes as its first wire arrives
  const g0 = ex.groups.map((_, g) => {
    const k = flat.indexOf(g)
    return k < 0 ? 1 : 0.7 * (k / Math.max(1, flat.length)) + 0.3
  })

  const per = ex.variants[0]?.length ?? 1
  return (
    <div ref={root} className="an-cf-ex" data-on={on ? '' : undefined} aria-hidden={!on} style={css({ '--w': 0 })}>
      <div className="an-cf-in">
        <span className="an-cf-pic" aria-hidden>
          <span>{ex.title[0]}</span>
          <span>{ex.title[1]}</span>
        </span>
        <div className="an-cf-sheet">
          <p className="an-cf-sh">
            <b>{cases.sheetTitle}</b>
            <span>{ex.total} checks</span>
          </p>
          <ul className="an-cf-blocks">
            {ex.variants.map((v, vi) => (
              <li key={vi}>
                <span>Variant {String.fromCharCode(65 + vi)}</span>
                <span className="an-cf-sq">
                  {v.map((g, ci) => (
                    <i key={ci} data-src={g} style={css({ '--i': (vi * per + ci) / flat.length, '--tone': CASE_TONES[ex.groups[g].kind] })} />
                  ))}
                </span>
              </li>
            ))}
          </ul>
        </div>
      </div>
      <svg className="an-cf-wires" viewBox={`0 0 ${wires.w || 1} ${wires.h || 1}`} preserveAspectRatio="none" fill="none" aria-hidden>
        {wires.list.map((w, i) => (
          <path key={i} d={w.d} pathLength={1} stroke={CASE_TONES[ex.groups[w.g].kind]} style={css({ '--i': w.i })} />
        ))}
      </svg>
      <div className="an-cf-out">
        <p className="an-cf-oh">{ex.result}</p>
        {ex.groups.map((g, gi) => (
          <div key={g.label} className="an-cf-g" data-dst={gi} data-open={g.kind !== 'full' ? '' : undefined} style={css({ '--tone': CASE_TONES[g.kind], '--g0': g0[gi] })}>
            <b>{g.n}</b>
            <strong>{g.label}</strong>
          </div>
        ))}
      </div>
      <ol className="an-cf-steps">
        {ex.steps.map((s, si) => (
          <li key={si} data-k={si}>
            <b>{cases.steps[si]}</b>
            <span>{s}</span>
          </li>
        ))}
      </ol>
    </div>
  )
}

/**
 * 4. Copied from decignal's "See the work an AI application can take on":
 * twelve scroll steps, three examples of four steps each. Each example's
 * checks colour in and wire across to the results as it plays.
 */
export function Cases() {
  const sec = useRef<HTMLElement>(null)
  const tabs = useRef<HTMLParagraphElement>(null)
  const [s, setS] = useState(0)
  const at = Math.floor(s / 4)
  const step = s % 4
  const last = useRef<string[]>(cases.items.map(() => ''))

  useHeld(sec, (p) => {
    setS(Math.min(11, Math.floor(12.0001 * p)))
    cases.items.forEach((_, a) => {
      const w = clamp((3 * p - a - 0.18) / 0.5).toFixed(3)
      if (w !== last.current[a]) {
        last.current[a] = w
        sec.current?.querySelectorAll<HTMLElement>('.an-cf-ex')[a]?.style.setProperty('--w', w)
      }
    })
  })

  // the underline slides to the active tab
  useEffect(() => {
    const p = tabs.current
    if (!p) return
    const measure = () => {
      const t = p.querySelectorAll<HTMLElement>('span')[at]
      if (!t) return
      p.style.setProperty('--tx', `${t.offsetLeft}px`)
      p.style.setProperty('--tw', String(t.offsetWidth))
    }
    measure()
    // web fonts and resizes change the tab widths
    let live = true
    document.fonts?.ready.then(() => live && measure())
    const ro = new ResizeObserver(measure)
    ro.observe(p)
    return () => {
      live = false
      ro.disconnect()
    }
  }, [at])

  const ex = cases.items[at]
  return (
    <section ref={sec} className="an-cases" aria-labelledby="an-cases-h">
      <div className="an-stage">
        <div className="an-story-head">
          <h2 id="an-cases-h">
            {cases.lines[0]} <span>{cases.lines[1]}</span>
          </h2>
          <p>{cases.lede}</p>
        </div>
        <div className="an-cf" data-step={step}>
          <div className="an-cf-tabs">
            <p ref={tabs}>
              {cases.items.map((c, i) => (
                <span key={c.key} data-on={i === at ? '' : undefined}>
                  {c.tab}
                </span>
              ))}
            </p>
            <Link href={ex.link.href}>
              {ex.link.label} <ArrowRight size={15} aria-hidden />
            </Link>
          </div>
          <div className="an-cf-stack">
            {cases.items.map((c, a) => (
              <Example key={c.key} ex={c} a={a} on={a === at} />
            ))}
          </div>
        </div>
      </div>
    </section>
  )
}
