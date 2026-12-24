'use client'

import { Logo } from '@/components/reel/kit'
import gsap from 'gsap'
import { SplitText } from 'gsap/SplitText'
import Link from 'next/link'
import { useRouter } from 'next/navigation'
import { useEffect, useRef, useState } from 'react'
import { createBand } from './band'
import { createPalms } from './palms'
import { heroTestCards, heroTestCopy as copy } from './content'
import './hero-test.css'

gsap.registerPlugin(SplitText)

const MONTHS = ['JAN.', 'FEB.', 'MAR.', 'APR.', 'MAY', 'JUN.', 'JUL.', 'AUG.', 'SEP.', 'OCT.', 'NOV.', 'DEC.']
const pad = (n: number) => String(n).padStart(2, '0')
const label = (i: number) => `${pad(i + 1)} · ${heroTestCards[i].title}`

/** Visitor's local date and time, like the reference's top-right stamp. */
function useClock() {
  const [now, setNow] = useState<Date | null>(null)
  useEffect(() => {
    setNow(new Date())
    const id = window.setInterval(() => setNow(new Date()), 15000)
    return () => window.clearInterval(id)
  }, [])
  if (!now) return ['', '']
  const off = -now.getTimezoneOffset()
  const zone = `UTC${off >= 0 ? '+' : '-'}${Math.floor(Math.abs(off) / 60)}${Math.abs(off) % 60 ? ':' + pad(Math.abs(off) % 60) : ''}`
  return [`${MONTHS[now.getMonth()]} ${now.getDate()}, ${now.getFullYear()}`, `${pad(now.getHours())}:${pad(now.getMinutes())} ${zone}`]
}

/**
 * Swaps the text in a two-layer mask: the current words or lines slide up
 * and out while the next ones rise in (reference: 0.32 s / 0.26 s, sine.inOut).
 */
function swapText(cur: HTMLElement, next: HTMLElement, text: string, type: 'words' | 'lines', splits: SplitText[]) {
  splits.forEach((s) => s.revert())
  splits.length = 0
  next.textContent = text
  gsap.set([cur, next], { yPercent: 0, autoAlpha: 1 })
  const a = SplitText.create(cur, { type, mask: type })
  const b = SplitText.create(next, { type, mask: type })
  splits.push(a, b)
  const out = type === 'words' ? a.words : a.lines
  const inn = type === 'words' ? b.words : b.lines
  const dur = type === 'words' ? 0.32 : 0.26
  const each = type === 'words' ? 0.04 : 0.05
  gsap.set(inn, { yPercent: 110, autoAlpha: 0 })
  const tl = gsap.timeline()
  tl.to(out, { yPercent: -110, autoAlpha: 0, duration: dur, ease: 'sine.inOut', stagger: each }, 0)
  tl.to(inn, { yPercent: 0, autoAlpha: 1, duration: dur, ease: 'sine.inOut', stagger: each }, type === 'words' ? 0.05 : 0.06)
  tl.add(() => {
    splits.forEach((s) => s.revert())
    splits.length = 0
    cur.textContent = text
    next.textContent = ''
  })
  return tl
}

export default function HeroTest({ fontClass = '' }: { fontClass?: string }) {
  const router = useRouter()
  const [date, time] = useClock()
  const stage = useRef<HTMLDivElement>(null)
  const back = useRef<HTMLCanvasElement>(null)
  const palms = useRef<HTMLCanvasElement>(null)
  const front = useRef<HTMLCanvasElement>(null)
  const titleCur = useRef<HTMLSpanElement>(null)
  const titleNext = useRef<HTMLSpanElement>(null)
  const descCur = useRef<HTMLSpanElement>(null)
  const descNext = useRef<HTMLSpanElement>(null)
  const live = useRef<HTMLParagraphElement>(null)
  const bubble = useRef<HTMLDivElement>(null)
  const bubbleCur = useRef<HTMLSpanElement>(null)
  const bubbleNext = useRef<HTMLSpanElement>(null)

  useEffect(() => {
    const el = stage.current
    if (!el || !back.current || !front.current) return
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    const coarse = window.matchMedia('(pointer: coarse)').matches
    const titleSplits: SplitText[] = []
    const descSplits: SplitText[] = []
    const revertAll = () => [titleSplits, descSplits].forEach((l) => (l.forEach((x) => x.revert()), (l.length = 0)))
    let shown = -1
    let captionTl: gsap.core.Timeline | null = null

    // Cursor bubble: follows with a 0.5 s power3 lag, pops in with an elastic.
    const b = bubble.current
    const useBubble = !!b && !reduced && !coarse
    let bubbleOn = false
    let bubbleText = 'DRAG'
    let bubbleTl: gsap.core.Timeline | null = null
    let placed = false
    const bx = useBubble ? gsap.quickTo(b!, 'x', { duration: 0.5, ease: 'power3' }) : null
    const by = useBubble ? gsap.quickTo(b!, 'y', { duration: 0.5, ease: 'power3' }) : null
    if (useBubble) gsap.set(b!, { x: 0, y: 0, rotation: -30, scale: 0, opacity: 0, transformOrigin: 'left center' })
    const moveBubble = (e: PointerEvent) => {
      if (!useBubble || e.pointerType !== 'mouse') return
      const x = e.clientX + 13
      const y = e.clientY - 43
      if (!placed) {
        gsap.set(b!, { x, y })
        placed = true
      }
      bx!(x)
      by!(y)
    }
    const setBubbleText = (text: string) => {
      if (text === bubbleText || !bubbleCur.current || !bubbleNext.current) return
      bubbleText = text
      bubbleTl?.kill()
      const cur = bubbleCur.current
      const nxt = bubbleNext.current
      nxt.textContent = text
      gsap.set(nxt, { yPercent: 110, autoAlpha: 0 })
      gsap.set(cur, { yPercent: 0, autoAlpha: 1 })
      bubbleTl = gsap
        .timeline()
        .to(cur, { yPercent: -110, autoAlpha: 0, duration: 0.32, ease: 'sine.inOut' }, 0)
        .to(nxt, { yPercent: 0, autoAlpha: 1, duration: 0.32, ease: 'sine.inOut' }, 0)
        .add(() => {
          cur.textContent = text
          gsap.set(cur, { yPercent: 0, autoAlpha: 1 })
          nxt.textContent = ''
          gsap.set(nxt, { yPercent: 110, autoAlpha: 0 })
        })
    }
    const onHover = (over: boolean | null) => {
      if (!useBubble) return
      if (over === null) {
        if (bubbleOn) {
          bubbleOn = false
          gsap.killTweensOf(b!, 'opacity,scale,rotation')
          gsap.to(b!, { duration: 0.3, ease: 'sine.inOut', opacity: 1, rotation: -30, scale: 0 })
        }
        return
      }
      if (!bubbleOn) {
        bubbleOn = true
        gsap.killTweensOf(b!, 'opacity,scale,rotation')
        gsap.to(b!, { duration: 1.7, delay: 0.1, ease: 'elastic.out(1, 0.4)', opacity: 1, rotation: 0, scale: 1 })
      }
      setBubbleText(over ? 'VIEW' : 'DRAG')
    }

    const onIndex = (raw: number, instant: boolean) => {
      const i = ((raw % heroTestCards.length) + heroTestCards.length) % heroTestCards.length
      if (i === shown) return
      const card = heroTestCards[i]
      // Announce only when the visitor is driving the band, not on every autoplay step.
      if (live.current && el.contains(document.activeElement)) live.current.textContent = `Card ${i + 1} of ${heroTestCards.length}: ${card.title}`
      const tc = titleCur.current
      const tn = titleNext.current
      const dc = descCur.current
      const dn = descNext.current
      if (!tc || !tn || !dc || !dn) return
      const interrupted = !!captionTl?.isActive()
      captionTl?.kill()
      if (shown < 0 || instant) {
        revertAll()
        tc.textContent = label(i)
        dc.textContent = card.description
        tn.textContent = dn.textContent = ''
        gsap.set([tc, tn, dc, dn], { yPercent: 0, autoAlpha: 1 })
      } else {
        if (interrupted) {
          // Interrupted mid-swap: settle on the card that was showing before starting the next swap.
          revertAll()
          tc.textContent = label(shown)
          dc.textContent = heroTestCards[shown].description
          tn.textContent = dn.textContent = ''
          gsap.set([tc, tn, dc, dn], { yPercent: 0, autoAlpha: 1 })
        }
        captionTl = gsap.timeline()
        captionTl.add(swapText(tc, tn, label(i), 'words', titleSplits), 0)
        captionTl.add(swapText(dc, dn, card.description, 'lines', descSplits), 0)
      }
      shown = i
    }

    const stop = createBand(el, back.current, front.current, heroTestCards, {
      onIndex,
      onHover,
      onNavigate: (href) => router.push(href),
    })
    const stopPalms = palms.current ? createPalms(palms.current, el) : () => {}
    window.addEventListener('pointermove', moveBubble)
    return () => {
      stop()
      stopPalms()
      window.removeEventListener('pointermove', moveBubble)
      captionTl?.kill()
      bubbleTl?.kill()
      revertAll()
      if (b) gsap.killTweensOf(b)
    }
  }, [router])

  return (
    <main className={`ht ${fontClass}`}>
      <header className="ht-meta" aria-label="Status">
        <p>
          <span>{copy.meta.left[0]}</span>
          <span className="ht-meta__dim">{copy.meta.left[1]}</span>
        </p>
        <Link className="ht-meta__center" href={copy.meta.center.href}>
          <span>{copy.meta.center.label}</span>
          <span className="ht-meta__dim">{copy.meta.center.sub}</span>
        </Link>
        <p className="ht-meta__right">
          <span>{date}</span>
          <span className="ht-meta__dim">
            {time && <span className="ht-meta__dot" aria-hidden="true" />}
            {time}
          </span>
        </p>
      </header>

      <div
        ref={stage}
        className="ht-stage"
        role="region"
        aria-roledescription="carousel"
        aria-label="Spinning card band. Drag, click a card to open it, or use the arrow keys and Enter."
        tabIndex={0}
      >
        <div className="ht-underlay">
          <div className="ht-heading">
            <h1 className="ht-title">
              <span>{copy.title[0]}</span>
              <span>{copy.title[1]}</span>
            </h1>
            <p className="ht-title ht-title--right">
              {copy.right}
              <span className="ht-callout">
                <span>{copy.callout}</span>
              </span>
            </p>
          </div>
        </div>
        <canvas ref={back} className="ht-canvas" aria-hidden="true" />
        {/* Two 3D palms between the back and front halves of the ring, as in the reference. */}
        <canvas ref={palms} className="ht-canvas ht-centre" aria-hidden="true" />
        <div className="ht-ground" aria-hidden="true" />
        <canvas ref={front} className="ht-canvas ht-canvas--front" aria-hidden="true" />

        <div className="ht-captions">
          <p className="ht-caption ht-caption--title">
            <span className="ht-caption__mask">
              <span ref={titleCur} className="ht-caption__line">
                {label(0)}
              </span>
              <span ref={titleNext} className="ht-caption__line" aria-hidden="true" />
            </span>
          </p>
          <p className="ht-caption ht-caption--desc">
            <span className="ht-caption__mask">
              <span ref={descCur} className="ht-caption__line">
                {heroTestCards[0].description}
              </span>
              <span ref={descNext} className="ht-caption__line" aria-hidden="true" />
            </span>
          </p>
        </div>
        <p ref={live} className="ht-live" aria-live="polite" />

        {/* Without the canvas (or before images load) the cards stay a plain strip of links. */}
        <ul className="ht-fallback">
          {heroTestCards.map((c) => (
            <li key={c.href + c.title}>
              <Link href={c.href}>
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={c.src} alt={c.title} loading="lazy" />
              </Link>
            </li>
          ))}
        </ul>
      </div>

      <nav className="ht-dock" aria-label="Main">
        <Link className="ht-dock__logo" href="/" aria-label="RivinityADS home">
          <Logo size={26} />
          <span>
            Rivinity<b>ADS</b>
          </span>
        </Link>
        <span className="ht-dock__divider" aria-hidden="true" />
        <div className="ht-dock__brand">
          <strong>{copy.dock.title}</strong>
          <span className="ht-dock__marquee" aria-hidden="true">
            <span>
              {[...copy.dock.marquee, ...copy.dock.marquee].map((m, i) => (
                <span key={i}>{m} • </span>
              ))}
            </span>
          </span>
        </div>
        <span className="ht-dock__dots" aria-hidden="true">
          <i />
          <i />
          <i />
          <i />
        </span>
      </nav>

      <div ref={bubble} className="ht-bubble" aria-hidden="true">
        <span ref={bubbleCur}>DRAG</span>
        <span ref={bubbleNext} />
      </div>
    </main>
  )
}
