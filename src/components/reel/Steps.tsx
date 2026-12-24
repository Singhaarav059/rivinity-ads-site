'use client'

import { useEffect, useRef, useState } from 'react'
import { reelSteps } from '@/data/reel'
import { ScrollTrigger, reduced, TextLink } from './kit'
import { StepIcon } from './Doodles'
import { Founder } from './Founder'
import { Shader, CONTOUR } from './Shader'
import { Marked } from './Mark'

type Pt = [number, number]

/**
 * Centripetal Catmull-Rom through points -> cubic Bezier path. The uniform
 * variant overshoots where neighbouring points are unevenly spaced and draws
 * cusps and little self-knots; the centripetal one (alpha 0.5) never does.
 */
function spline(pts: Pt[]) {
  const dist = (a: Pt, b: Pt) => Math.sqrt(Math.hypot(b[0] - a[0], b[1] - a[1])) // |ab|^0.5
  let d = `M${pts[0][0].toFixed(1)},${pts[0][1].toFixed(1)}`
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[i - 1] ?? pts[i]
    const p1 = pts[i]
    const p2 = pts[i + 1]
    const p3 = pts[i + 2] ?? p2
    const d1 = dist(p0, p1)
    const d2 = dist(p1, p2)
    const d3 = dist(p2, p3)
    const ctl = (a: Pt, b: Pt, c: Pt, da: number, db: number): Pt =>
      // control point next to b, pulled toward c and away from a
      da < 1e-6 || db < 1e-6
        ? [b[0] + (c[0] - b[0]) / 3, b[1] + (c[1] - b[1]) / 3]
        : [0, 1].map(
            (k) => (da * da * c[k] - db * db * a[k] + (2 * da * da + 3 * da * db + db * db) * b[k]) / (3 * da * (da + db)),
          ) as Pt
    const c1 = ctl(p0, p1, p2, d1, d2)
    const c2 = ctl(p3, p2, p1, d3, d2)
    d += ` C${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`
  }
  return d
}

export function Steps() {
  const wrap = useRef<HTMLDivElement>(null)
  const path = useRef<SVGPathElement>(null)
  const [d, setD] = useState('')
  const [box, setBox] = useState({ w: 1, h: 1 })
  const [on, setOn] = useState(-1)
  const [railOn, setRailOn] = useState(false)

  // Build the line from where the nodes and the lanyard actually sit, so it
  // fits any width. Re-run on resize.
  useEffect(() => {
    const el = wrap.current
    if (!el) return
    const build = () => {
      const r = el.getBoundingClientRect()
      const w = r.width
      const h = el.offsetHeight
      const at = (q: Element | null): Pt => {
        if (!q) return [w / 2, h / 2]
        const b = q.getBoundingClientRect()
        return [b.left - r.left + b.width / 2, b.top - r.top + b.height / 2]
      }
      const nodes = Array.from(el.querySelectorAll('.rl-step__node')).map(at)
      const phone = w <= 640 // same split as the step layout CSS
      const pts: Pt[] = []
      if (phone) {
        // phones: the line keeps to a right-hand gutter so it never crosses the words
        pts.push([w - 26, 0], [w - 24, 40]) // starts at the green's top edge
        nodes.forEach((n, i) => {
          pts.push(n)
          const next = nodes[i + 1]
          // one soft swing out to the gutter between nodes
          if (next) pts.push([w - 18, n[1] + (next[1] - n[1]) * 0.5])
        })
      } else {
        // As in the reel, the line is a sideways wave: it comes down out of
        // the section above a little left of centre, and every node sits on a
        // turning point. The line swings out to the node, turns round it and
        // sweeps back across in one long diagonal. Words sit on the outer side
        // of each node, so the middle is the line's.
        // Offsets below were measured off the reel's HD frames on a 1440px
        // page (x scales with the width, y with the gap between nodes).
        // x offsets scale with the real spread between the node columns
        // (702px on the reel's 1440px frames), so the curves keep their shape
        // at any width without kinks or back-tracks
        const mean = (xs: number[]) => xs.reduce((a, b) => a + b, 0) / Math.max(1, xs.length)
        const rightX = mean(nodes.filter((n) => n[0] > w / 2).map((n) => n[0]))
        const leftX = mean(nodes.filter((n) => n[0] <= w / 2).map((n) => n[0]))
        const X = rightX > leftX ? (rightX - leftX) / 702 : w / 1440
        const REF_GAP = 320 // the gap between nodes on those frames
        // starts at the green's top edge, nothing loose above it, and clear
        // of the heading's words where node 1 sits under the heading
        const h2 = el.querySelector('.rl-steps__head h2')
        const headRight = h2 ? h2.getBoundingClientRect().right - r.left : 0
        pts.push([Math.max(w * 0.5, headRight + 30), 0])
        nodes.forEach((n, i) => {
          const right = n[0] > w / 2
          const next = nodes[i + 1]
          const g = next ? (next[1] - n[1]) / REF_GAP : 1
          const off = (dx: number, dy: number, k = g): Pt => [n[0] + dx * X, n[1] + dy * k]
          const gIn = i > 0 ? (n[1] - nodes[i - 1][1]) / REF_GAP : 1
          // arrive: the first node in one long arc from above, the others
          // shallow from the left, left nodes almost level from the right
          if (i === 0) pts.push(off(-97, -127, 1), off(-16, -46, 1))
          else if (i === 2) pts.push(off(-32, -54, gIn)) // the loop's glide runs straight in
          else if (right) pts.push(off(-290, -110, gIn), off(-58, -53, gIn)) // shallow, from the left
          else pts.push(off(146, -104, gIn))
          pts.push(n)
          if (!next) return
          if (right) {
            // a tight bend at the node, then the long shallow diagonal
            pts.push(off(-51, 58))
          } else if (i === 1) {
            // The reel's single loop, after the second node: hook straight
            // down, round the bottom, up the loop's right side, over the
            // top, down across itself, then a long glide to the next node.
            pts.push(off(-5, 81), off(30, 139), off(123, 170), off(251, 128), off(297, 58))
            pts.push(off(251, 0), off(204, 12), off(193, 81), off(228, 139), off(309, 197), off(471, 216))
          } else {
            // a short hook down, then a long, nearly level arc out to the right
            pts.push(off(10, 40), off(146, 75))
          }
        })
      }
      // out of the green into the founder: one wide loop, then the rail
      const rail = el.querySelector('.rl-lanyard__pin')
      const last = nodes[nodes.length - 1] ?? [w / 2, h / 2]
      const greenEnd = (el.querySelector('.rl-steps') as HTMLElement | null)?.offsetHeight ?? h * 0.6
      const pin = at(rail)
      if (phone) {
        pts.push([last[0], greenEnd - 40])
        pts.push([w * 0.5, greenEnd + 70], [w * 0.34, greenEnd + 150], [w * 0.16, greenEnd + 70], [w * 0.3, greenEnd + 30])
        pts.push([pin[0] - w * 0.18, pin[1] + 4])
      } else {
        // As in the reel: a swing right off the last node, straight down
        // into the white, one big curl to the left (round the bottom, up the
        // left side, over the top, back across), then out level along the rail.
        // Fixed pixel offsets measured off the reel (the curl does not scale
        // with the node gap).
        pts.push([last[0] + w * 0.06, last[1] + 40], [w * 0.44, Math.max(last[1] + 110, greenEnd + 20)])
        pts.push([w * 0.43, greenEnd + 175], [w * 0.33, greenEnd + 240], [w * 0.2, greenEnd + 165])
        pts.push([w * 0.24, greenEnd + 55], [w * 0.33, greenEnd + 90], [w * 0.46, pin[1] + 14])
      }
      if (rail) pts.push(pin, [w + 60, pin[1] - 8])
      setBox({ w, h })
      setD(spline(pts))
    }
    build()
    const ro = new ResizeObserver(build)
    ro.observe(el)
    // A late web font can move the nodes sideways without resizing the wrap.
    let live = true
    document.fonts?.ready.then(() => live && build())
    return () => {
      live = false
      ro.disconnect()
    }
  }, [])

  // Scroll: the tip of the line stays near 62% of the viewport height.
  useEffect(() => {
    const el = wrap.current
    const p = path.current
    if (!el || !p || !d) return
    const len = p.getTotalLength()
    const N = 600
    const lens: number[] = []
    const maxY: number[] = []
    // m maps scroll to length. A plain running max of y stays flat wherever
    // the path climbs or runs sideways, so that whole stretch was drawn in one
    // frame; letting m creep forward per px of path spreads it over the scroll.
    // CREEP is small because the wave's diagonals only fall ~0.45px per px of
    // path: more built up a lead there and the tip drifted up the screen.
    // CLIMB is larger so the loop and the curl draw round over ~150px of
    // scroll instead of in a few frames.
    const CREEP = 0.12
    const CLIMB = 0.35
    const step = len / N
    const pts: DOMPoint[] = []
    for (let i = 0; i <= N; i++) {
      lens.push((len * i) / N)
      pts.push(p.getPointAtLength(lens[i]))
    }
    // Sample index where the path actually passes an element: the nearest
    // sample, searched forward from `from`. (Reading nodes off maxY lit the
    // node after the loop too early: the creep keeps growing while it climbs.)
    const r = el.getBoundingClientRect()
    const nearest = (q: Element | null, from: number) => {
      if (!q) return N
      const b = q.getBoundingClientRect()
      const nx = b.left - r.left + b.width / 2
      const ny = b.top - r.top + b.height / 2
      let best = from
      let bestD = Infinity
      for (let i = from; i <= N; i++) {
        const dd = Math.hypot(pts[i].x - nx, pts[i].y - ny)
        if (dd < bestD) {
          bestD = dd
          best = i
        }
      }
      return best
    }
    let from = 0
    const nodeI = Array.from(el.querySelectorAll('.rl-step__node')).map((n) => (from = nearest(n, from)))
    const nodeL = nodeI.map((i) => lens[i])
    // The card shows once the line reaches the lanyard pin. The run past the
    // pin, off the right edge, slides out over the next 80px of scroll.
    const pinI = nearest(el.querySelector('.rl-lanyard__pin'), from)
    let m = -Infinity
    for (let i = 0; i <= N; i++) {
      const climb = i > 0 && pts[i].y < pts[i - 1].y
      m = i <= pinI ? Math.max(m + (climb ? CLIMB : CREEP) * step, pts[i].y) : m + 80 / Math.max(1, N - pinI)
      maxY.push(m)
    }
    const railL = lens[pinI]
    p.style.strokeDasharray = `${len} ${len}`
    const draw = (l: number) => {
      p.style.strokeDashoffset = String(len - l)
      let k = -1
      nodeL.forEach((nl, i) => {
        if (l >= nl - 4) k = i
      })
      setOn(k)
      setRailOn(l >= railL)
    }
    if (reduced()) {
      draw(len)
      return
    }
    const update = () => {
      const now = el.getBoundingClientRect()
      const target = window.innerHeight * 0.62 - now.top
      let lo = 0
      let hi = N
      while (lo < hi) {
        const mid = (lo + hi) >> 1
        if (maxY[mid] < target) lo = mid + 1
        else hi = mid
      }
      draw(lens[Math.min(N, lo)])
    }
    const st = ScrollTrigger.create({
      trigger: el,
      start: 'top bottom',
      end: 'bottom top',
      onUpdate: update,
    })
    // Set the line from where the page is now: onUpdate does not fire until
    // the trigger's progress changes, and the line would show fully drawn.
    update()
    return () => st.kill()
  }, [d])

  return (
    <div className="rl-linestory" ref={wrap}>
      <svg className="rl-line" viewBox={`0 0 ${box.w} ${box.h}`} width={box.w} height={box.h} aria-hidden="true">
        {/* One crisp stroke like the reel, no blur filter: the line is redrawn
            every scroll frame and a filter re-blurs the whole path each time. */}
        <path ref={path} d={d} className="rl-line__lime" />
      </svg>

      <section className="rl-steps" id="process">
        <Shader frag={CONTOUR} className="rl-steps__contour" />
        <div className="rl-steps__head">
          <h2 className="rl-h2 rl-h2--light">
            {reelSteps.title[0]}
            <br />
            <Marked kind="squiggle">{reelSteps.title[1]}</Marked>
          </h2>
          <p>{reelSteps.body}</p>
          <TextLink href={reelSteps.link.href} label={reelSteps.link.label} className="rl-tlink--lime" />
        </div>
        <ol className="rl-steps__list">
          {reelSteps.steps.map((s, i) => (
            <li key={s.title} className={`rl-step rl-step--${i % 2 ? 'l' : 'r'}${on >= i ? ' is-on' : ''}`}>
              <span className="rl-step__node">
                <StepIcon name={s.icon} />
              </span>
              <div className="rl-step__text">
                <span className="rl-fig">{String(i + 1).padStart(2, '0')}</span>
                <h3>{s.title}</h3>
                <p>{s.body}</p>
              </div>
            </li>
          ))}
        </ol>
      </section>

      <Founder railOn={railOn} />
    </div>
  )
}
