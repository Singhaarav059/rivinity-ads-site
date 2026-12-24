'use client'

import { useEffect, useRef, type CSSProperties } from 'react'
import Link from 'next/link'
import { ArrowRight } from 'lucide-react'
import { four, inkOn } from './data'
import { attr, clamp, useHeld, useWake } from './held'

const css = (o: Record<string, string | number>) => o as CSSProperties

/**
 * 2. Copied from decignal's "Four industries" file folders: one folder per
 * kind of advertiser. Scroll (or hover/focus) opens a folder: it grows,
 * its card straightens and three sheets rise out of it.
 */
export function Four() {
  const sec = useRef<HTMLElement>(null)
  const stage = useRef<HTMLDivElement>(null)
  const open = useRef(0)
  const step = useRef(0)
  const set = (i: number) => {
    if (i === open.current) return
    open.current = i
    sec.current?.querySelectorAll('.an-fold-row > li').forEach((li, k) => attr(li, 'data-on', k === i))
  }
  useWake(stage)
  useHeld(sec, (p) => {
    const t = Math.min(3, Math.floor(4 * clamp((p - 0.04) / 0.8)))
    // only a new scroll step moves the folder, so a hover choice stays put
    if (t !== step.current) {
      step.current = t
      set(t)
    }
  })
  useEffect(() => {
    const lis = Array.from(sec.current?.querySelectorAll<HTMLLIElement>('.an-fold-row > li') ?? [])
    const offs = lis.map((li, i) => {
      const go = () => set(i)
      li.addEventListener('pointerenter', go)
      li.addEventListener('focusin', go)
      return () => {
        li.removeEventListener('pointerenter', go)
        li.removeEventListener('focusin', go)
      }
    })
    return () => offs.forEach((f) => f())
  }, [])

  return (
    <section ref={sec} className="an-t" style={css({ '--h': '240svh' })} aria-labelledby="an-four-h">
      <div ref={stage} className="an-st an-fold" data-wait="">
        <div className="an-fold-head">
          <h2 id="an-four-h" className="an-up">
            {four.lines[0]} <span>{four.lines[1]}</span>
          </h2>
          <p className="an-up" style={css({ '--k': 1 })}>
            {four.body}
          </p>
        </div>
        <div className="an-folders">
          <ul className="an-fold-row">
            {four.items.map((it, i) => (
              <li key={it.key} data-on={i === 0 ? '' : undefined} style={css({ '--i': i, '--c': it.color, '--on-c': inkOn(it.color) })}>
                <ul className="an-recs" aria-label={`${it.name}: example setup`}>
                  {it.recs.map((r, j) => (
                    <li key={r} style={css({ '--j': j })}>
                      <strong>{r}</strong>
                      {j === it.recs.length - 1 && <small>{it.tags}</small>}
                    </li>
                  ))}
                </ul>
                <Link href={it.link.href}>
                  <span className="an-fold-pic" aria-hidden>
                    <i />
                    <em>{it.tags.split(' · ')[0]}</em>
                  </span>
                  <span className="an-fold-body">
                    <span className="an-fold-bg" aria-hidden />
                    <span className="an-fold-tab" aria-hidden />
                    <span className="an-fold-top">
                      <strong>{it.name}</strong>
                      <span className="an-fold-who">{it.who}</span>
                    </span>
                    <em>
                      {it.link.label} <ArrowRight size={15} aria-hidden />
                    </em>
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  )
}
