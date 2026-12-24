'use client'

import { useEffect, useLayoutEffect, useRef, useState } from 'react'
import {
  AppWindow,
  ArrowRight,
  BarChart3,
  Bell,
  Building2,
  Check,
  Code2,
  Copy,
  CreditCard,
  FileDown,
  Globe,
  Image as ImageIcon,
  IndianRupee,
  Landmark,
  Layers,
  LayoutGrid,
  LineChart,
  Link2,
  MessageSquare,
  Newspaper,
  PanelTop,
  Play,
  RectangleHorizontal,
  Ruler,
  Shapes,
  ShieldCheck,
  Smartphone,
  Target,
  Wallet,
  type LucideIcon,
} from 'lucide-react'
import { reelOnTop } from '@/data/reel'
import { gsap, Go } from './kit'
import './ontop.css'

const ICONS: Record<string, LucideIcon> = {
  AppWindow,
  BarChart3,
  Bell,
  Building2,
  Code2,
  Copy,
  CreditCard,
  FileDown,
  Globe,
  Image: ImageIcon,
  IndianRupee,
  Landmark,
  Layers,
  LayoutGrid,
  LineChart,
  Link2,
  MessageSquare,
  Newspaper,
  PanelTop,
  Play,
  RectangleHorizontal,
  Ruler,
  Shapes,
  ShieldCheck,
  Smartphone,
  Target,
  Wallet,
}
const Icon = ({ name, size = 16 }: { name: string; size?: number }) => {
  const I = ICONS[name] ?? Layers
  return <I size={size} strokeWidth={1.75} aria-hidden="true" />
}

// Items shown per column before "and N more".
const SHOW = 6
// Fully folded, each panel is turned this far (alternating), like a folded leaflet.
const FOLD_DEG = 70
// Same query as the CSS that makes the section tall and the stage sticky.
const PIN_MQ = '(min-width: 900px) and (min-height: 600px) and (prefers-reduced-motion: no-preference)'

/*
 * Scroll timeline, measured from the reference section. The trigger runs from the
 * section's top at mid-screen ('top 50%') to the end of the pinned stretch
 * ('bottom bottom'): half a screen of approach, then one screen pinned, so 1.5
 * screens in all. Positions below are fractions of that.
 */
const T_DOCK = 1 / 3 // section top reaches the top of the screen; the pin starts
const U_DOCK = 0.3 // how far it has unfolded by then
const T_FLAT = 1.09 / 1.5 // flat after ~59% of a screen of pinned scroll
const T_ITEMS = [0.2 / 1.5 + T_DOCK, 0.51 / 1.5 + T_DOCK] // rows light up one by one
const T_RAIL = [0.617 / 1.5 + T_DOCK, 0.783 / 1.5 + T_DOCK]
const T_DROPS = [0.772 / 1.5 + T_DOCK, 0.95 / 1.5 + T_DOCK]

/**
 * "No rip and replace": a heading, a belt of everything RivinityADS works with,
 * then five columns that start folded like a leaflet and open as you scroll
 * while the stage is pinned. Rows light up one by one, a rail wipes in and drops
 * a line into each column. Phones, short screens and reduced motion get it flat.
 */
export function OnTop() {
  const ref = useRef<HTMLElement>(null)
  const [run, setRun] = useState(false)
  // `play`: the scroll story is active (large screens). Kept in state, not set on
  // the element by hand, because React rewrites the section's className.
  const [play, setPlay] = useState(false)
  const d = reelOnTop
  const all = d.columns.flatMap((c) => c.items.map((it) => ({ ...it, tone: c.tone })))

  // the belt only moves while the section is on screen
  useEffect(() => {
    const el = ref.current
    if (!el) return
    const io = new IntersectionObserver((es) => setRun(es[es.length - 1].isIntersecting))
    io.observe(el)
    return () => io.disconnect()
  }, [])

  // layout effect: the fold is applied before first paint, so the panels never
  // flash flat when the section is already on screen at load
  useLayoutEffect(() => {
    const el = ref.current
    if (!el) return
    const mm = gsap.matchMedia()
    mm.add(PIN_MQ, () => {
      const q = gsap.utils.selector(el)
      const track = q('.rl-ontop__track')[0] as HTMLElement | undefined
      const dropsEl = q('.rl-ontop__drops')[0] as HTMLElement | undefined
      if (!track || !dropsEl) return
      setPlay(true)
      const panels = q('.rl-ontop__panel')
      const rows = q('.rl-ontop__list li')
      const n = panels.length
      const mid = (n - 1) / 2
      const rot = panels.map((p) => gsap.quickSetter(p, 'rotationY', 'deg'))
      const tx = panels.map((p) => gsap.quickSetter(p, 'x', 'px'))
      const shade = q('.rl-ontop__shade').map((s) => gsap.quickSetter(s, 'opacity'))
      let pw = track.offsetWidth / n

      // u: 0 folded, 1 flat. Each panel turns (1 - u) * FOLD_DEG, alternating, and is
      // pulled toward the middle by what the turn takes off its width, so the
      // edges keep touching (the reference does this with negative margins).
      const st = { u: 0, lit: 0, d: 0 }
      const fold = () => {
        const a = (1 - st.u) * FOLD_DEG
        const pull = pw * (Math.cos((a * Math.PI) / 180) - 1)
        for (let i = 0; i < n; i++) {
          rot[i](i % 2 ? -a : a)
          tx[i]((i - mid) * pull)
          shade[i](1 - st.u)
        }
      }
      let shown = -1
      const light = () => {
        const k = Math.round(st.lit)
        if (k === shown) return
        shown = k
        rows.forEach((r, i) => r.classList.toggle('is-on', i < k))
      }
      const drop = () => dropsEl.style.setProperty('--d', st.d.toFixed(4))

      const tl = gsap.timeline({
        defaults: { ease: 'none' },
        scrollTrigger: {
          trigger: el,
          start: 'top 50%',
          end: 'bottom bottom',
          scrub: true,
          onRefresh: () => {
            pw = track.offsetWidth / n
            fold()
          },
        },
      })
      tl.to(st, { u: U_DOCK, duration: T_DOCK, onUpdate: fold }, 0)
      tl.to(st, { u: 1, duration: T_FLAT - T_DOCK, onUpdate: fold }, T_DOCK)
      tl.to(st, { lit: rows.length, duration: T_ITEMS[1] - T_ITEMS[0], onUpdate: light }, T_ITEMS[0])
      tl.fromTo(
        q('.rl-ontop__rail'),
        { clipPath: 'inset(0% 100% 0% 0% round 14px)', y: -14 },
        { clipPath: 'inset(0% 0% 0% 0% round 14px)', y: 0, duration: T_RAIL[1] - T_RAIL[0], ease: 'power2.inOut' },
        T_RAIL[0],
      )
      tl.to(st, { d: 1, duration: T_DROPS[1] - T_DROPS[0], ease: 'power2.inOut', onUpdate: drop }, T_DROPS[0])
      tl.set({}, {}, 1)
      fold()
      light()
      drop()

      return () => {
        // quickSetters write inline styles outside the matchMedia context, so
        // undo them by hand: panels flat and unshaded when the mode switches off
        gsap.set(panels, { clearProps: 'transform' })
        gsap.set(q('.rl-ontop__shade'), { clearProps: 'opacity' })
        setPlay(false)
        rows.forEach((r) => r.classList.remove('is-on'))
        dropsEl.style.removeProperty('--d')
      }
    })
    return () => mm.revert()
  }, [])

  return (
    <section
      ref={ref}
      className={`rl-ontop${run ? ' is-run' : ''}${play ? ' is-play' : ''}`}
      aria-labelledby="rl-ontop-title"
    >
      <div className="rl-ontop__stage">
        <div className="rl-ontop__head">
          <h2 id="rl-ontop-title" className="rl-h2 rl-ontop__title">
            {d.title[0]}{' '}
            <span>{d.title[1]}</span>
          </h2>
          <p className="rl-ontop__body">{d.body}</p>
        </div>

        <div className="rl-ontop__belt">
          <p className="rl-ontop__badge">
            <b>{all.length}</b> {d.badge}
          </p>
          <div className="rl-ontop__lane">
            {/* two identical rows, each sliding its own width, so the loop has no seam */}
            {[0, 1].map((copy) => (
              <ul key={copy} className="rl-ontop__row" aria-hidden={copy === 1 || undefined}>
                {all.map((it) => (
                  <li key={it.label + it.tone} className={`rl-ontop__tone--${it.tone}`}>
                    <Icon name={it.icon} size={22} />
                    {it.label}
                  </li>
                ))}
              </ul>
            ))}
          </div>
        </div>

        <div className="rl-ontop__board">
          <div className="rl-ontop__rail">
            <i className="rl-ontop__mark" aria-hidden="true" />
            <b>{d.rail.lead}</b>
            <span>{d.rail.text}</span>
            <span className="rl-ontop__note">
              <Check size={15} strokeWidth={2} aria-hidden="true" />
              {d.rail.note}
            </span>
          </div>
          <div className="rl-ontop__drops" aria-hidden="true">
            {d.columns.map((c) => (
              <i key={c.title} />
            ))}
          </div>
          <div className="rl-ontop__track" role="region" aria-label="What RivinityADS connects" tabIndex={0}>
            {d.columns.map((c) => (
              <article key={c.title} className={`rl-ontop__panel rl-ontop__tone--${c.tone}`}>
                <h3 className="rl-ontop__ptitle">
                  <span className="rl-ontop__gi">
                    <Icon name={c.icon} size={17} />
                  </span>
                  {c.title}
                </h3>
                <p className="rl-ontop__count">{c.items.length} supported</p>
                <ul className="rl-ontop__list" role="list">
                  {c.items.slice(0, SHOW).map((it) => (
                    <li key={it.label}>
                      <span className="rl-ontop__logo">
                        <Icon name={it.icon} size={15} />
                      </span>
                      <span>{it.label}</span>
                      <i className="rl-ontop__dot" aria-hidden="true" />
                    </li>
                  ))}
                </ul>
                {c.items.length > SHOW && (
                  <p className="rl-ontop__more">
                    and {c.items.length - SHOW} more
                    <span className="sr-only">: {c.items.slice(SHOW).map((it) => it.label).join(', ')}</span>
                  </p>
                )}
                <span className="rl-ontop__shade" aria-hidden="true" />
              </article>
            ))}
          </div>
        </div>

        <div className="rl-ontop__foot">
          <span className="rl-ontop__legend">
            <i className="rl-ontop__dot" aria-hidden="true" />
            {d.legend}
          </span>
          <Go href={d.link.href} className="rl-ontop__link">
            {d.link.label}
            <ArrowRight size={16} aria-hidden="true" />
          </Go>
        </div>
      </div>
    </section>
  )
}
