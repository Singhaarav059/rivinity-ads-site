'use client'

import { useEffect, useRef, type RefObject } from 'react'
import { gsap } from '@/components/reel/kit'

export const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v))
let rmq: MediaQueryList | null = null
/** Cached query, so per-frame callers do not create a new MediaQueryList each tick. */
export const isReduced = () => {
  if (typeof matchMedia === 'undefined') return false
  rmq ??= matchMedia('(prefers-reduced-motion: reduce)')
  return rmq.matches
}

type Held = { el: HTMLElement; fn: { current: (p: number) => void }; s: number; last: number }
const helds = new Set<Held>()
const rects = new Map<Held, DOMRect>()
/**
 * One ticker for every section: all rects are read first, then all callbacks
 * write, so one section's writes never force layout for the next one's read.
 */
function tickAll(_t: number, dt: number) {
  helds.forEach((h) => rects.set(h, h.el.getBoundingClientRect()))
  const vh = window.innerHeight
  helds.forEach((h) => {
    const r = rects.get(h)!
    if (r.top > 2.5 * vh || r.bottom < -1.5 * vh) {
      h.s = -1
      return
    }
    const target = clamp(-r.top / Math.max(1, r.height - vh))
    if (h.s < 0 || isReduced() || Math.abs(target - h.s) > 0.3) h.s = target
    else {
      const d = Math.min(50, dt || 16.7)
      h.s += (target - h.s) * (1 - Math.exp(-d / 70))
      if (Math.abs(target - h.s) < 2e-4) h.s = target
    }
    if (h.s !== h.last) {
      h.last = h.s
      h.fn.current(h.s)
    }
  })
  rects.clear()
}

/**
 * decignal's `held`: progress through a tall section whose stage is sticky.
 * p = -top / (height - viewport), eased toward the target each frame with a
 * 70 ms time constant (jumps straight there on a big skip, or under reduced
 * motion). Off-screen sections (2.5 viewports below, 1.5 above) skip the callback.
 */
export function useHeld(ref: RefObject<HTMLElement | null>, cb: (p: number) => void) {
  const fn = useRef(cb)
  useEffect(() => {
    fn.current = cb
  })
  useEffect(() => {
    const el = ref.current
    if (!el) return
    const h: Held = { el, fn, s: -1, last: -1 }
    helds.add(h)
    // child effects run before SiteShell adds Lenis to the ticker; join a frame
    // later so this reads the scroll position Lenis has just set
    let id = 0
    if (helds.size === 1) id = requestAnimationFrame(() => gsap.ticker.add(tickAll))
    return () => {
      cancelAnimationFrame(id)
      helds.delete(h)
      if (!helds.size) gsap.ticker.remove(tickAll)
    }
  }, [ref])
}

/** decignal's `wake`: [data-wait] holds the entrance until 30% of the stage is in view. */
export function useWake(ref: RefObject<HTMLElement | null>, threshold = 0.3) {
  useEffect(() => {
    const el = ref.current
    if (!el) return
    const t = matchMedia('(max-aspect-ratio: 10/11)').matches ? Math.min(threshold, 0.1) : threshold
    const io = new IntersectionObserver(
      ([e]) => {
        if (e.isIntersecting) {
          delete el.dataset.wait
          io.disconnect()
        }
      },
      { threshold: t },
    )
    io.observe(el)
    return () => io.disconnect()
  }, [ref, threshold])
}

/** Set or clear a boolean data attribute without touching React state. */
export function attr(el: Element, name: string, on: boolean) {
  if (on) el.setAttribute(name, '')
  else el.removeAttribute(name)
}
