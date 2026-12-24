/**
 * Twisted card band: a ring of cards on a cylinder, drawn with 2D canvas.
 * Each card is cut into thin vertical strips; every strip is mapped onto its
 * projected quad with one affine drawImage, so the ring can wave and twist.
 * Back-facing strips go to the back canvas (behind the centre layer) and are
 * faded towards the page colour; front-facing strips go to the front canvas.
 *
 * Numbers follow the reference (palms.works/en/works, measured 2026-12-18):
 * 14 cards, autoplay one card every 4 s with a 1.75 s quint ease, drag with
 * momentum and snap, a spring that twists the band with drag speed.
 */

export type BandCard = { src: string; href: string }

type Point = { x: number; y: number; z: number }
type SpinePoint = { top: Point; bottom: Point; facing: number; bearing: number; u: number }
type Strip = { a: SpinePoint; b: SpinePoint; mirror: boolean; src: HTMLCanvasElement; z: number }
type Hit = { index: number; x0: number; y0: number; x1: number; y1: number; z: number; spine: SpinePoint[] }

export type BandHooks = {
  /** Called with the card index nearest the front (not wrapped to the card list). */
  onIndex: (index: number, instant: boolean) => void
  /** Called with whether the pointer is over a card; null when it left the stage. */
  onHover: (overCard: boolean | null) => void
  onNavigate: (href: string) => void
}

const CFG = {
  // 14 slots; images repeat by index, so the card list should divide 14 (7 does).
  count: 14,
  aspect: 1.28,
  gap: 7,
  corner: 3,
  size: 110,
  depth: 3,
  tilt: 0.18,
  offsetY: 0.02,
  lean: 1,
  backFade: 0.7,
  waves: 2,
  waveHeight: 0.26,
  twist: 5,
  flow: 0.1,
  autoplay: 40,
  autoplayEase: 1.75,
  autoplayRest: 4,
  smoothing: 6,
  momentum: 0.6,
  sensitivity: 1,
  parallax: 0.5,
  shade: 0.55,
  gloss: 0.2,
  shadow: 0.35,
  background: '#ffffff', // keep equal to .ht background in hero-test.css
}

const TAU = Math.PI * 2
const DEG = Math.PI / 180
const mod = (a: number, n: number) => ((a % n) + n) % n
const clamp = (v: number, lo: number, hi: number) => Math.max(lo, Math.min(hi, v))
/** Quint in-out, the reference's autoplay curve. */
const quintInOut = (v: number) => {
  const t = clamp(v, 0, 1)
  return t < 0.5 ? 16 * t ** 5 : 1 - (-2 * t + 2) ** 5 / 2
}

const STEP = TAU / CFG.count
const CARD_ARC = STEP * (1 - CFG.gap / 100)
const CARD_H = CARD_ARC / CFG.aspect

function roundClip(ctx: CanvasRenderingContext2D, w: number, h: number, r: number) {
  if (r <= 0.5) return
  ctx.beginPath()
  ctx.moveTo(r, 0)
  ctx.arcTo(w, 0, w, h, r)
  ctx.arcTo(w, h, 0, h, r)
  ctx.arcTo(0, h, 0, 0, r)
  ctx.arcTo(0, 0, w, 0, r)
  ctx.closePath()
  ctx.clip()
}

function drawCover(ctx: CanvasRenderingContext2D, img: HTMLImageElement, w: number, h: number) {
  const s = Math.max(w / img.naturalWidth, h / img.naturalHeight)
  const sw = w / s
  const sh = h / s
  ctx.drawImage(img, (img.naturalWidth - sw) * 0.5, (img.naturalHeight - sh) * 0.5, sw, sh, 0, 0, w, h)
}

function pointInQuad(px: number, py: number, a: Point, b: Point, c: Point, d: Point) {
  const e1 = (b.x - a.x) * (py - a.y) - (b.y - a.y) * (px - a.x)
  const e2 = (c.x - b.x) * (py - b.y) - (c.y - b.y) * (px - b.x)
  const e3 = (d.x - c.x) * (py - c.y) - (d.y - c.y) * (px - c.x)
  const e4 = (a.x - d.x) * (py - d.y) - (a.y - d.y) * (px - d.x)
  return !((e1 < 0 || e2 < 0 || e3 < 0 || e4 < 0) && (e1 > 0 || e2 > 0 || e3 > 0 || e4 > 0))
}

export function createBand(stage: HTMLElement, back: HTMLCanvasElement, front: HTMLCanvasElement, cards: BandCard[], hooks: BandHooks) {
  const bctx = back.getContext('2d')
  const fctx = front.getContext('2d')
  if (!bctx || !fctx || !cards.length) return () => {}

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)')
  let destroyed = false
  let visible = true
  let raf = 0
  let last = 0

  const images = cards.map((c) => {
    const img = new Image()
    img.decoding = 'async'
    img.onload = img.onerror = () => !destroyed && kick()
    img.src = c.src
    return img
  })
  const ready = (img: HTMLImageElement) => img.complete && img.naturalWidth > 0

  // Sizes
  let W = 1
  let H = 1
  let scale = 1 // projection scale (px)
  let pxPerRad = 1 // drag pixels per radian of rotation
  let dpr = 1

  // Motion state
  let target = 0 // rotation goal (rad)
  let rot = 0 // drawn rotation (rad)
  let phase = 0 // wave flow phase
  let twistOff = 0 // spring-driven extra twist from drag speed
  let twistVel = 0
  let parX = 0
  let parY = 0
  let mouse = { x: 0, y: 0 }
  // Autoplay: autoT runs 0→1 during a move; rest counts idle seconds.
  let autoT = 1
  let rest = 0
  let autoFrom = 0
  let autoTo = 0
  const stopAuto = () => {
    autoT = 1
    rest = 0
  }

  type Drag = { id: number; x: number; y: number; moved: number; target: number; captured: boolean; speed: number; at: number; time: number }
  let drag: Drag | null = null
  let hits: Hit[] = []
  let hover = { x: 0, y: 0, inside: false }
  let lastIndex = Number.NaN
  let rect = stage.getBoundingClientRect()
  let focused = false
  let overCard = false

  const texCache = new WeakMap<HTMLImageElement, HTMLCanvasElement>()
  const cardTex = (img: HTMLImageElement, h: number) => {
    const w = Math.max(1, Math.round(h * CFG.aspect))
    const r = Math.min(w, h) * (CFG.corner / 100)
    const hit = texCache.get(img)
    if (hit && hit.width === w && hit.height === h) return hit
    const c = document.createElement('canvas')
    const ctx = c.getContext('2d')
    if (!ctx) return null
    c.width = w
    c.height = h
    roundClip(ctx, w, h, r)
    drawCover(ctx, img, w, h)
    texCache.set(img, c)
    return c
  }

  // One scratch canvas per card: the texture with shading baked in this frame.
  const scratch: { canvas: HTMLCanvasElement; ctx: CanvasRenderingContext2D }[] = []
  const scratchFor = (i: number, tex: HTMLCanvasElement) => {
    let s = scratch[i]
    if (!s) {
      const canvas = document.createElement('canvas')
      s = scratch[i] = { canvas, ctx: canvas.getContext('2d') as CanvasRenderingContext2D }
    }
    const { canvas, ctx } = s
    if (canvas.width !== tex.width || canvas.height !== tex.height) {
      canvas.width = tex.width
      canvas.height = tex.height
    }
    ctx.globalCompositeOperation = 'source-over'
    ctx.globalAlpha = 1
    ctx.clearRect(0, 0, canvas.width, canvas.height)
    ctx.drawImage(tex, 0, 0)
    return s
  }

  /** Bakes side shading, a soft gloss and edge-on fade into the card texture. */
  const shadeTex = (ctx: CanvasRenderingContext2D, w: number, h: number, spine: SpinePoint[], mirror: boolean) => {
    const n = Math.min(spine.length, 13)
    const band = (color: (p: SpinePoint) => string) => {
      const g = ctx.createLinearGradient(0, 0, w, 0)
      for (let k = 0; k < n; k++) {
        const p = spine[Math.round((k * (spine.length - 1)) / (n - 1))]
        g.addColorStop(mirror ? 1 - p.u : p.u, color(p))
      }
      ctx.fillStyle = g
      ctx.fillRect(0, 0, w, h)
    }
    ctx.globalCompositeOperation = 'source-atop'
    band((p) => `rgba(0,0,0,${(CFG.shade * (1 - Math.abs(p.facing)) ** 1.6).toFixed(3)})`)
    band((p) => `rgba(255,255,255,${(p.facing > 0 ? CFG.gloss * 0.42 * Math.exp(-(((p.bearing + 0.38) / 0.24) ** 2)) : 0).toFixed(3)})`)
    ctx.globalCompositeOperation = 'destination-out'
    band((p) => `rgba(0,0,0,${(1 - Math.min(1, Math.abs(p.facing) / 0.22) ** 2).toFixed(3)})`)
  }

  /** Maps one texture strip onto the quad between two spine points (affine). */
  const drawStrip = (a: SpinePoint, b: SpinePoint, mirror: boolean, src: HTMLCanvasElement, overlap: number, ctx: CanvasRenderingContext2D) => {
    const o = mirror ? b : a
    const s = mirror ? a : b
    let dx = (s.top.x - o.top.x + s.bottom.x - o.bottom.x) * 0.5
    let dy = (s.top.y - o.top.y + s.bottom.y - o.bottom.y) * 0.5
    const len = Math.hypot(dx, dy)
    if (len < 0.01) return
    const grow = (len + overlap) / len // widen a touch so strips never show seams
    dx *= grow
    dy *= grow
    ctx.setTransform(dpr * dx, dpr * dy, dpr * (o.bottom.x - o.top.x), dpr * (o.bottom.y - o.top.y), dpr * o.top.x, dpr * o.top.y)
    const sx = (mirror ? 1 - b.u : a.u) * src.width
    const sw = Math.max(0.01, Math.min((b.u - a.u) * src.width * grow, src.width - sx))
    ctx.drawImage(src, sx, 0, sw, src.height, 0, 0, 1, 1)
  }

  const cardAt = (x: number, y: number) => {
    let best: Hit | null = null
    for (const h of hits) {
      if (x < h.x0 || x > h.x1 || y < h.y0 || y > h.y1) continue
      for (let k = 1; k < h.spine.length; k++) {
        const a = h.spine[k - 1]
        const b = h.spine[k]
        if (pointInQuad(x, y, a.top, b.top, b.bottom, a.bottom)) {
          if (!best || h.z > best.z) best = h
          break
        }
      }
    }
    return best
  }

  const resize = () => {
    const r = (rect = stage.getBoundingClientRect())
    W = Math.max(1, r.width)
    H = Math.max(1, r.height)
    const d = CFG.depth
    const tilt = CFG.tilt * 34 * DEG
    const c = Math.sqrt(d * d - 1)
    const tall = ((CARD_H + 2 * CFG.waveHeight * CARD_H) * c) / (d - 1) + Math.sin(tilt) * c * (1 / (d - 1) + 1 / (d + 1))
    scale = Math.min(W * (W < 600 ? 0.42 : 0.34), (H * 0.84) / Math.max(0.5, tall)) * (CFG.size / 100) * c
    pxPerRad = scale / (d - 1)
    dpr = Math.min(window.devicePixelRatio || 1, 2)
    for (const [cv, ctx] of [
      [back, bctx],
      [front, fctx],
    ] as const) {
      cv.width = Math.ceil(W * dpr)
      cv.height = Math.ceil(H * dpr)
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0)
    }
    kick()
  }

  const canRun = () => visible && !document.hidden && !destroyed
  function kick() {
    if (!raf && canRun()) {
      last = performance.now()
      raf = requestAnimationFrame(frame)
    }
  }

  function frame(now: number) {
    raf = 0
    if (!canRun()) return
    const dt = Math.min((now - last) / 1000, 0.05)
    last = now
    const still = reduced.matches

    // Autoplay: after 4 s at rest, ease one card forward.
    const autoMoving = !still && !drag && CFG.autoplay > 0 && autoT < 1
    if (!still && !drag && CFG.autoplay > 0) {
      if (autoMoving) {
        autoT = Math.min(1, autoT + dt / Math.max(0.12, CFG.autoplayEase))
        target = autoFrom + (autoTo - autoFrom) * quintInOut(autoT)
        rot = target
      } else {
        rest += dt
        // Pause (WCAG 2.2.2): no new move while the band has focus or a card is hovered.
        if (Math.abs(target - rot) > 0.002 || focused || overCard) rest = 0
        else if (rest >= CFG.autoplayRest) {
          rest = 0
          autoT = 0
          autoFrom = Math.round(rot / STEP) * STEP
          autoTo = autoFrom + STEP
          target = autoFrom
          rot = autoFrom
        }
      }
    } else if (drag) stopAuto()

    const before = rot
    if (!autoMoving) rot += (target - rot) * (still ? 1 : 1 - Math.exp(-CFG.smoothing * dt))
    const speed = ((rot - before) / Math.max(dt, 0.001)) * pxPerRad
    if (!still) phase += CFG.flow * dt
    const pull = still ? 0 : clamp(speed / 1600, -1, 1) * CFG.momentum * 0.7
    twistVel += (81 * (pull - twistOff) - 18 * twistVel) * dt
    twistOff = still ? 0 : twistOff + twistVel * dt
    if (still) twistVel = 0
    const par = still ? 0 : CFG.parallax
    parX += (mouse.x * par - parX) * (1 - Math.exp(-6 * dt))
    parY += (mouse.y * par - parY) * (1 - Math.exp(-6 * dt))
    if (Math.abs(rot) > TAU * 50) {
      const wrap = Math.trunc(rot / TAU) * TAU
      rot -= wrap
      target -= wrap
      autoFrom -= wrap
      autoTo -= wrap
      if (drag) drag.target -= wrap
    }

    bctx!.setTransform(dpr, 0, 0, dpr, 0, 0)
    bctx!.clearRect(0, 0, W, H)
    fctx!.setTransform(dpr, 0, 0, dpr, 0, 0)
    fctx!.clearRect(0, 0, W, H)

    const d = CFG.depth
    const pitch = (CFG.tilt * 34 + parY * 10) * DEG
    const roll = (CFG.lean + parX * 6) * DEG
    const cp = Math.cos(pitch)
    const sp = Math.sin(pitch)
    const cr = Math.cos(roll)
    const sr = Math.sin(roll)
    const cx = W * 0.5
    const cy = H * (0.5 + CFG.offsetY) - ((scale * Math.sin(pitch)) / (d - Math.cos(pitch))) * 0.42
    const waveAmp = CFG.waveHeight * CARD_H
    const twist = CFG.twist * DEG
    const project = (x: number, y: number, z: number): Point => {
      const ry = y * cp - z * sp
      const rz = z * cp + y * sp
      const k = scale / (d - rz)
      const px = x * k
      const py = -ry * k
      return { x: cx + px * cr - py * sr, y: cy + px * sr + py * cr, z: rz }
    }

    // Soft floor shadow under the ring.
    if (CFG.shadow > 0) {
      const c = project(0, -(CARD_H * 0.5 + waveAmp) * 1.25, 0)
      const rx = (scale / Math.sqrt(d * d - 1)) * 1.05
      const ry = Math.max(6, rx * Math.abs(sp) * 0.45 + 10)
      bctx!.save()
      bctx!.translate(c.x, c.y)
      bctx!.rotate(roll)
      bctx!.scale(1, ry / rx)
      const g = bctx!.createRadialGradient(0, 0, 0, 0, 0, rx)
      g.addColorStop(0, `rgba(0,0,0,${0.32 * CFG.shadow})`)
      g.addColorStop(0.55, `rgba(0,0,0,${0.12 * CFG.shadow})`)
      g.addColorStop(1, 'rgba(0,0,0,0)')
      bctx!.fillStyle = g
      bctx!.beginPath()
      bctx!.arc(0, 0, rx, 0, TAU)
      bctx!.fill()
      bctx!.restore()
    }

    const texH = Math.min(1536, Math.ceil(pxPerRad * CARD_H * 1.15 * dpr))
    const segs = Math.max(6, Math.min(96, Math.ceil((CARD_ARC * pxPerRad) / 3)))
    const backStrips: Strip[] = []
    const frontStrips: Strip[] = []
    hits = []

    for (let i = 0; i < CFG.count; i++) {
      const img = images[mod(i, images.length)]
      const tex = ready(img) ? cardTex(img, texH) : null
      if (!tex) continue
      const start = i * STEP - rot - CARD_ARC * 0.5
      const spine: SpinePoint[] = new Array(segs + 1)
      let x0 = Infinity
      let x1 = -Infinity
      let y0 = Infinity
      let y1 = -Infinity
      let frontSum = 0
      let facingSum = 0
      let zSum = 0
      for (let k = 0; k <= segs; k++) {
        const a = start + (CARD_ARC * k) / segs
        const wave = CFG.waves * a + phase
        const lift = waveAmp * Math.sin(wave)
        const lean = twist * Math.cos(wave) + twistOff * Math.sin(wave + 1)
        const sl = Math.sin(lean)
        const cl = Math.cos(lean)
        const sa = Math.sin(a)
        const ca = Math.cos(a)
        const half = CARD_H * 0.5
        const top = project(sa + sl * sa * half, lift + cl * half, ca + sl * ca * half)
        const bottom = project(sa - sl * sa * half, lift - cl * half, ca - sl * ca * half)
        // Surface normal vs. view direction: >0 faces the camera.
        const nx = sa * cl
        const ny0 = -sl
        const nz0 = ca * cl
        const ny = ny0 * cp - nz0 * sp
        const nz = nz0 * cp + ny0 * sp
        const vx = -sa
        const vy = -(lift * cp - ca * sp)
        const vz = d - (ca * cp + lift * sp)
        const facing = (nx * vx + ny * vy + nz * vz) / Math.hypot(vx, vy, vz)
        spine[k] = { top, bottom, facing, bearing: Math.atan2(nx, nz), u: k / segs }
        x0 = Math.min(x0, top.x, bottom.x)
        x1 = Math.max(x1, top.x, bottom.x)
        y0 = Math.min(y0, top.y, bottom.y)
        y1 = Math.max(y1, top.y, bottom.y)
        zSum += (top.z + bottom.z) * 0.5
        facingSum += facing
        if (facing > 0.04) frontSum += facing
      }
      const mirror = facingSum < 0
      if (frontSum > 0 && x1 > x0) hits.push({ index: i, x0, y0, x1, y1, z: zSum / spine.length, spine })
      const s = scratchFor(i, tex)
      shadeTex(s.ctx, tex.width, tex.height, spine, mirror)
      for (let k = 1; k < spine.length; k++) {
        const a = spine[k - 1]
        const b = spine[k]
        ;(a.facing + b.facing > 0 ? frontStrips : backStrips).push({
          a,
          b,
          mirror,
          src: s.canvas,
          z: (a.top.z + a.bottom.z + b.top.z + b.bottom.z) * 0.25,
        })
      }
    }

    const paint = (list: Strip[], ctx: CanvasRenderingContext2D) => {
      list.sort((p, q) => p.z - q.z)
      for (const s of list) drawStrip(s.a, s.b, s.mirror, s.src, 1.2, ctx)
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0)
    }
    paint(backStrips, bctx!)
    if (CFG.backFade > 0 && backStrips.length) {
      // Wash the far side of the ring towards the page colour.
      bctx!.save()
      bctx!.setTransform(dpr, 0, 0, dpr, 0, 0)
      bctx!.globalCompositeOperation = 'source-atop'
      bctx!.globalAlpha = CFG.backFade
      bctx!.fillStyle = CFG.background
      bctx!.fillRect(0, 0, W, H)
      bctx!.restore()
    }
    paint(frontStrips, fctx!)
    stage.toggleAttribute('data-ready', backStrips.length + frontStrips.length > 0)

    const showing = Math.round((autoT < 1 && autoT < 0.38 ? autoFrom : autoT < 1 ? autoTo : target) / STEP)
    if (showing !== lastIndex) {
      hooks.onIndex(showing, Number.isNaN(lastIndex) || still)
      lastIndex = showing
    }
    updateHover()

    const settling =
      drag ||
      Math.abs(target - rot) > 1e-4 ||
      Math.abs(twistOff) > 0.001 ||
      Math.abs(twistVel) > 0.001 ||
      Math.abs(parX - mouse.x * par) > 0.001 ||
      Math.abs(parY - mouse.y * par) > 0.001 ||
      (!still && (CFG.autoplay > 0 || CFG.flow > 0))
    if (settling) kick()
  }

  const updateHover = () => {
    if (!hover.inside) return hooks.onHover(null)
    const over = !drag && !!cardAt(hover.x - rect.left, hover.y - rect.top)
    overCard = over
    stage.toggleAttribute('data-over-card', over)
    hooks.onHover(over)
  }

  const stepBy = (dir: number) => {
    stopAuto()
    target = (Math.round(target / STEP) + dir) * STEP
    kick()
  }

  const ac = new AbortController()
  const on = (el: EventTarget, type: string, fn: (e: never) => void, opts?: AddEventListenerOptions) =>
    el.addEventListener(type, fn as EventListener, { ...opts, signal: ac.signal })

  on(stage, 'pointerdown', (e: PointerEvent) => {
    if (e.button !== 0 || (e.target as Element).closest('a,button')) return
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY, moved: 0, target, captured: e.pointerType !== 'touch', speed: 0, at: e.clientX, time: performance.now() }
    if (drag.captured) {
      stage.setPointerCapture(e.pointerId)
      stage.toggleAttribute('data-dragging', true)
    }
    updateHover()
  })
  on(stage, 'pointermove', (e: PointerEvent) => {
    if (e.pointerType === 'mouse' && !drag) {
      const r = (rect = stage.getBoundingClientRect())
      hover = { x: e.clientX, y: e.clientY, inside: true }
      mouse = { x: clamp(((e.clientX - r.left) / r.width) * 2 - 1, -1, 1), y: clamp(((e.clientY - r.top) / r.height) * 2 - 1, -1, 1) }
      updateHover()
      kick()
    }
    if (!drag || e.pointerId !== drag.id) return
    const dx = e.clientX - drag.x
    const dy = e.clientY - drag.y
    drag.moved = Math.max(drag.moved, Math.hypot(dx, dy))
    if (!drag.captured) {
      // Touch: a vertical swipe scrolls the page, a horizontal one turns the band.
      if (Math.abs(dy) > Math.abs(dx) && Math.abs(dy) > 8) {
        drag = null
        return
      }
      if (Math.abs(dx) < 8) return
      drag.captured = true
      stage.setPointerCapture(e.pointerId)
      stage.toggleAttribute('data-dragging', true)
    }
    const t = performance.now()
    drag.speed = drag.speed * 0.6 + ((e.clientX - drag.at) / Math.max(1, t - drag.time)) * 1000 * 0.4
    drag.at = e.clientX
    drag.time = t
    target = drag.target - (dx * CFG.sensitivity) / pxPerRad
    kick()
  })
  on(stage, 'pointerleave', (e: PointerEvent) => {
    if (e.pointerType !== 'mouse') return
    hover.inside = false
    overCard = false
    mouse = { x: 0, y: 0 }
    stage.removeAttribute('data-over-card')
    hooks.onHover(null)
    kick()
  })
  const release = (e: PointerEvent) => {
    if (!drag || e.pointerId !== drag.id) return
    let href = ''
    // Only a real pointerup opens a card; cancel / lost capture (e.g. the browser took a scroll) just snaps.
    if (drag.moved < 14 && e.type === 'pointerup') {
      const r = stage.getBoundingClientRect()
      const hit = cardAt(e.clientX - r.left, e.clientY - r.top)
      href = hit ? cards[mod(hit.index, cards.length)].href : ''
    } else if (drag.captured) {
      // Fling, then snap to the nearest card in the direction of travel.
      if (performance.now() - drag.time < 90) target -= (clamp(drag.speed, -4000, 4000) * 0.3 * CFG.momentum * CFG.sensitivity) / pxPerRad
      const at = rot / STEP
      const delta = target / STEP - at
      target = (Math.abs(delta) < 0.18 ? Math.round(at) : delta > 0 ? Math.ceil(at + 1e-4) : Math.floor(at - 1e-4)) * STEP
    }
    const id = drag.id
    drag = null
    stage.removeAttribute('data-dragging')
    if (stage.hasPointerCapture(id)) stage.releasePointerCapture(id)
    updateHover()
    kick()
    if (href) hooks.onNavigate(href)
  }
  for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) on(stage, t, release)
  on(stage, 'keydown', (e: KeyboardEvent) => {
    if (e.target !== stage) return
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault()
      hooks.onNavigate(cards[mod(Math.round(target / STEP), cards.length)].href)
      return
    }
    if (!['ArrowRight', 'ArrowLeft', 'ArrowUp', 'ArrowDown', 'Home', 'End'].includes(e.key)) return
    e.preventDefault()
    stopAuto()
    if (e.key === 'Home') target = Math.round(target / TAU) * TAU
    else if (e.key === 'End') target = (Math.round(target / TAU) * CFG.count + CFG.count - 1) * STEP
    else stepBy(e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : -1)
    kick()
  })
  on(stage, 'focusin', () => (focused = true))
  on(stage, 'focusout', (e: FocusEvent) => {
    if (!stage.contains(e.relatedTarget as Node | null)) focused = false
  })
  on(reduced, 'change', kick)
  on(document, 'visibilitychange', () => {
    if (document.hidden) {
      cancelAnimationFrame(raf)
      raf = 0
    } else kick()
  })

  const ro = new ResizeObserver(resize)
  ro.observe(stage)
  const io = new IntersectionObserver((entries) => {
    visible = entries.some((e) => e.isIntersecting)
    if (visible) kick()
    else {
      cancelAnimationFrame(raf)
      raf = 0
    }
  })
  io.observe(stage)
  resize()

  return () => {
    destroyed = true
    cancelAnimationFrame(raf)
    raf = 0
    ac.abort()
    ro.disconnect()
    io.disconnect()
    images.forEach((i) => (i.onload = i.onerror = null))
    scratch.forEach((s) => s && (s.canvas.width = s.canvas.height = 1))
    back.width = back.height = front.width = front.height = 1
  }
}
