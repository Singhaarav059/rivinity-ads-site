'use client'

import { Fragment, useEffect, useRef, useState } from 'react'
import { reelProblem } from '@/data/reel'
import { gsap, Logo, reduced, ScrollTrigger } from './kit'
import './problem.css'

// Each input sits on its own row; every line ends at the hub's left edge.
const ROW_Y = [60, 140, 220, 300]
const HUB_Y = 180
// Wide: the reference's proportions. Narrow: the same drawing pulled in, so on a
// phone it scales down less and the labels stay readable (about 12px, not 8px).
const WIDE = { w: 560, chipX: 20, ctrl: 250, hubX: 330, resX: 404, resW: 150 }
const NARROW = { w: 422, chipX: 0, ctrl: 166, hubX: 206, resX: 262, resW: 158 }
const NARROW_MQ = '(max-width: 600px)'

/** One span per word (spaces between them stay real text), for the scroll fill-in. */
function Words({ text }: { text: string }) {
  const words = text.trim().split(/\s+/)
  return words.map((w, i) => (
    <Fragment key={i}>
      <span className="rl-problem__w">{w}</span>
      {i < words.length - 1 ? ' ' : null}
    </Fragment>
  ))
}

export function Problem() {
  const ref = useRef<HTMLElement>(null)
  // `run`: on screen now. `done`: the scroll story has connected everything.
  // The pulses only move when both are true.
  const [run, setRun] = useState(false)
  const [done, setDone] = useState(false)
  const [narrow, setNarrow] = useState(false)

  useEffect(() => {
    const mq = window.matchMedia(NARROW_MQ)
    const sync = () => setNarrow(mq.matches)
    sync()
    mq.addEventListener('change', sync)
    return () => mq.removeEventListener('change', sync)
  }, [])

  useEffect(() => {
    const el = ref.current
    if (!el) return
    // the last entry is the newest when several arrive in one batch (fast scroll)
    const io = new IntersectionObserver((es) => setRun(es[es.length - 1].isIntersecting))
    io.observe(el)
    return () => io.disconnect()
  }, [])

  // Scroll story, scrubbed by scroll (Lenis drives ScrollTrigger on the gsap ticker):
  // the heading, lead and body fill in word by word while each input lights up and draws its line
  // into the hub; then the hub switches on, the result slides out and "live" is marked.
  useEffect(() => {
    const el = ref.current
    if (!el) return
    if (reduced()) {
      setDone(true)
      return
    }
    const ctx = gsap.context(() => {
      const q = gsap.utils.selector(el)
      const tl = gsap.timeline({
        defaults: { ease: 'none' },
        scrollTrigger: {
          trigger: el,
          start: 'top 78%',
          // done by the time the section's middle reaches mid-screen, so the
          // finished drawing (and its pulses) is seen while the section is in view
          end: 'center 55%',
          scrub: true,
          onUpdate: (st) => setDone(st.progress > 0.995),
        },
      })
      // every word of the heading, lead and body fills in and rises, in reading
      // order, spread over 0 → 1.6 whatever the count; "live" (end of the lead) is
      // lit before its highlight sweeps in at 1.65
      // yPercent, not y in em: an em offset makes GSAP measure every word (one forced
      // layout per word), which showed up as layout cost on the first scroll down
      tl.from(q('.rl-problem__w'), { opacity: 0.12, yPercent: 30, stagger: { amount: 1.3 }, duration: 0.3 }, 0)
      // dash 1 gap 2: offset 1.01 hides the line fully (no round-cap dot at its start)
      q('.rl-problem__in').forEach((g, i) => {
        const at = 0.15 + i * 0.32
        tl.from(g.querySelectorAll('rect, circle, text'), { opacity: 0.25, duration: 0.2 }, at)
        tl.from(g.querySelector('.rl-problem__line'), { strokeDashoffset: 1.01, duration: 0.45 }, at + 0.1)
      })
      // svgOrigin in viewBox units, from the current geometry (rebuilt when it changes)
      tl.from(q('.rl-problem__hubg'), { opacity: 0.25, scale: 0.8, svgOrigin: `${L.hubX + 22} ${HUB_Y}`, duration: 0.25 }, 1.25)
      tl.from(q('.rl-problem__link'), { strokeDashoffset: 1.01, duration: 0.15 }, 1.45)
      tl.from(q('.rl-problem__resg'), { opacity: 0, x: -16, duration: 0.3 }, 1.55)
      tl.from(q('.rl-problem__hl'), { backgroundSize: '0% 100%', duration: 0.25 }, 1.65)
      // Tweens read their start styles the first time they render. Run the timeline
      // through once now and after every refresh, so those reads happen at load or
      // resize, never in the middle of a scroll.
      const warm = () => {
        const p = tl.progress()
        tl.progress(1, true).progress(p, true)
      }
      warm()
      ScrollTrigger.addEventListener('refresh', warm)
      return () => ScrollTrigger.removeEventListener('refresh', warm)
    }, el)
    // the drawing's height changes with the geometry: re-measure every trigger
    const raf = requestAnimationFrame(() => ScrollTrigger.refresh())
    return () => {
      cancelAnimationFrame(raf)
      ctx.revert()
    }
    // rebuilt when the geometry switches (phone ↔ wider) so origins and positions
    // match; L (used above) derives from narrow
  }, [narrow])

  const p = reelProblem
  const L = narrow ? NARROW : WIDE
  const chipEnd = L.chipX + 120
  const flow = (y: number) => `M${chipEnd} ${y} C${L.ctrl} ${y} ${L.ctrl} ${HUB_Y} ${L.hubX} ${HUB_Y}`
  return (
    <section
      ref={ref}
      id="problem"
      className={`rl-problem${run && done ? ' is-run' : ''}`}
      aria-labelledby="rl-problem-title"
    >
      <div className="rl-problem__text">
        <h2 id="rl-problem-title" className="rl-problem__title">
          <Words text={p.title} />
        </h2>
        <p className="rl-problem__lead">
          <Words text={p.lead} />{' '}
          <span className="rl-problem__w">
            <span className="rl-problem__hl">{p.live}</span>.
          </span>
        </p>
        <p className="rl-problem__body">
          <Words text={p.body} />
        </p>
      </div>

      <svg className="rl-problem__flow" viewBox={`0 0 ${L.w} 360`} aria-hidden="true">
        {p.inputs.map((input, i) => (
          <g key={input.label} className={`rl-problem__in rl-problem__in--${input.tone}`} style={{ ['--i' as string]: i }}>
            <path className="rl-problem__line" d={flow(ROW_Y[i])} pathLength={1} />
            <path className="rl-problem__pulse" d={flow(ROW_Y[i])} pathLength={1} />
            <rect className="rl-problem__chip" x={L.chipX} y={ROW_Y[i] - 18} width="120" height="36" rx="18" />
            <circle className="rl-problem__dot" cx={L.chipX + 22} cy={ROW_Y[i]} r="5" />
            <text className="rl-problem__chiptext" x={L.chipX + 36} y={ROW_Y[i] + 5}>
              {input.label}
            </text>
          </g>
        ))}
        <path className="rl-problem__link" d={`M${L.hubX + 44} ${HUB_Y} H${L.resX}`} pathLength={1} />
        <g className="rl-problem__hubg">
          <rect className="rl-problem__hub" x={L.hubX} y={HUB_Y - 22} width="44" height="44" rx="12" />
          <svg x={L.hubX + 10} y={HUB_Y - 12} width="24" height="24" viewBox="0 0 40 40" className="rl-problem__logo">
            <Logo size={40} />
          </svg>
        </g>
        <g className="rl-problem__resg">
          <rect className="rl-problem__result" x={L.resX} y={HUB_Y - 26} width={L.resW} height="52" rx="26" />
          <circle className="rl-problem__tick" cx={L.resX + 26} cy={HUB_Y} r="12" />
          <path className="rl-problem__check" d={`M${L.resX + 20} ${HUB_Y} l4 4 l8 -8`} />
          <text className="rl-problem__rtitle" x={L.resX + 46} y={HUB_Y - 3}>
            {p.result.title}
          </text>
          <text className="rl-problem__rsub" x={L.resX + 46} y={HUB_Y + 14}>
            {p.result.sub}
          </text>
        </g>
      </svg>
    </section>
  )
}
