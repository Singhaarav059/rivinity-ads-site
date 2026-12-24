/**
 * Two procedural 3D palm trees for /hero-test, drawn with three.js between the
 * back and front halves of the card band. Geometry is built here (no model
 * file). Camera, exposure, wind and mouse-gust spring follow the reference
 * (palms.works palm viewer: fov 34 at (0, 1.45, 4.8) looking at (0, 1.25, 0),
 * exposure 1.18, leaf sway 0.045–0.075 rad at 0.32–0.95 Hz, gust spring
 * frequency 6, damping 0.7).
 */
import * as THREE from 'three'

type Frond = {
  pivot: THREE.Group
  base: THREE.Quaternion
  ampX: number
  ampZ: number
  freqX: number
  freqZ: number
  phaseX: number
  phaseZ: number
  noise: number
  vibFreq: number
  vibAmp: number
}

type Tree = {
  root: THREE.Group
  crownPos: THREE.Vector3
  crown: THREE.Group
  fronds: Frond[]
  bendX: number
  bendZ: number
  velX: number
  velZ: number
}

type TreeSpec = { x: number; z: number; height: number; lean: number; yaw: number; reach: number; seed: number }

// Placed to match the reference frames at 1440x900: left palm crown at ~44% / 32%,
// right palm crown at ~58% / 20%, trunks running down under the ground fade.
const TREES: TreeSpec[] = [
  { x: -0.2, z: -0.25, height: 2.33, lean: -0.03, yaw: 0.4, reach: 0.9, seed: 3 },
  { x: 0.32, z: -0.45, height: 2.7, lean: 0.02, yaw: 3.69, reach: 0.95, seed: 11 },
]
const GROUND_Y = -0.55

function rng(seed: number) {
  let s = seed >>> 0
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0
    return s / 4294967296
  }
}

/** Smooth pseudo-noise in [-1, 1] (stand-in for the reference's 2D noise). */
const noise2 = (a: number, b: number) => 0.5 * Math.sin(a * 1.7 + b) + 0.3 * Math.sin(a * 0.63 + b * 2.1 + 1.3) + 0.2 * Math.sin(a * 2.9 - b * 0.7 + 0.4)

function barkTexture() {
  const c = document.createElement('canvas')
  c.width = 64
  c.height = 512
  const ctx = c.getContext('2d')!
  ctx.fillStyle = '#d9d3c8'
  ctx.fillRect(0, 0, 64, 512)
  const r = rng(7)
  for (let y = 0; y < 512; y += 9 + r() * 7) {
    ctx.fillStyle = `rgba(90,80,66,${0.18 + r() * 0.2})`
    ctx.fillRect(0, y, 64, 1 + r() * 1.5)
    ctx.fillStyle = 'rgba(255,255,255,0.18)'
    ctx.fillRect(0, y + 2, 64, 1)
  }
  for (let i = 0; i < 400; i++) {
    ctx.fillStyle = `rgba(70,60,50,${r() * 0.08})`
    ctx.fillRect(r() * 64, r() * 512, 1, 2 + r() * 6)
  }
  const t = new THREE.CanvasTexture(c)
  t.colorSpace = THREE.SRGBColorSpace
  t.wrapS = t.wrapT = THREE.RepeatWrapping
  return t
}

function trunkMesh(height: number, lean: number, mat: THREE.Material, rand: () => number) {
  const pts: THREE.Vector3[] = []
  for (let i = 0; i <= 6; i++) {
    const t = i / 6
    // A slight S-curve, leaning towards the crown.
    pts.push(new THREE.Vector3(lean * height * t * t + Math.sin(t * Math.PI) * 0.03 * (rand() - 0.5), height * t, Math.sin(t * Math.PI * 1.3) * 0.02))
  }
  const curve = new THREE.CatmullRomCurve3(pts)
  const tub = 64
  const rad = 10
  const geo = new THREE.TubeGeometry(curve, tub, 1, rad, false)
  const pos = geo.attributes.position
  const v = new THREE.Vector3()
  for (let i = 0; i <= tub; i++) {
    const t = i / tub
    const c = curve.getPointAt(t)
    // Taper from a flared base to a slim neck, with a crownshaft bulge near the top.
    const r = 0.034 - 0.012 * t + 0.022 * Math.exp(-t * 14) + 0.006 * Math.exp(-(((t - 0.93) / 0.04) ** 2))
    for (let j = 0; j <= rad; j++) {
      const k = i * (rad + 1) + j
      v.fromBufferAttribute(pos, k).sub(c).multiplyScalar(r).add(c)
      pos.setXYZ(k, v.x, v.y, v.z)
    }
  }
  // Keep TubeGeometry's radial normals: recomputing would crease the uv seam.
  const uv = geo.attributes.uv
  // TubeGeometry puts the length along u: swap so rings run around the trunk.
  for (let k = 0; k < uv.count; k++) uv.setXY(k, (k % (rad + 1)) / rad, Math.floor(k / (rad + 1)) / tub * height * 2.2)
  const mesh = new THREE.Mesh(geo, mat)
  return { mesh, top: curve.getPointAt(1) }
}

/** One pinnate frond along +X: a rachis with two rows of drooping leaflets. */
function frondGeometry(length: number, elevation: number, droop: number, rand: () => number, tone: number) {
  const positions: number[] = []
  const colors: number[] = []
  const N = 32
  const spine: THREE.Vector3[] = []
  const tang: THREE.Vector3[] = []
  let p = new THREE.Vector3()
  const step = length / N
  for (let i = 0; i <= N; i++) {
    const s = i / N
    const a = elevation - droop * s ** 1.4
    const d = new THREE.Vector3(Math.cos(a), Math.sin(a), 0)
    spine.push(p.clone())
    tang.push(d)
    p = p.clone().addScaledVector(d, step)
  }
  const dark = new THREE.Color().setRGB(0.035, 0.09, 0.025)
  const light = new THREE.Color().setRGB(0.11 + tone * 0.06, 0.24 + tone * 0.03, 0.06)
  const c = new THREE.Color()
  const push = (v: THREE.Vector3, col: THREE.Color) => {
    positions.push(v.x, v.y, v.z)
    colors.push(col.r, col.g, col.b)
  }
  const side = new THREE.Vector3()
  const dir = new THREE.Vector3()
  const up = new THREE.Vector3()
  for (let i = 2; i < N; i++) {
    const s = i / N
    const len = length * 0.3 * Math.sin(Math.PI * Math.min(1, s * 1.08)) ** 0.7 * (1 - 0.35 * s)
    if (len < 0.01) continue
    const t = tang[i]
    up.set(-t.y, t.x, 0)
    for (const sgn of [-1, 1]) {
      // Leaflets sweep forward and fold down into a V, with a little jitter.
      side.set(0, 0, sgn)
      dir
        .copy(side)
        .multiplyScalar(Math.cos(0.55 + rand() * 0.15))
        .addScaledVector(up, -Math.sin(0.55 + 0.4 * s + rand() * 0.15))
        .addScaledVector(t, 0.55 + rand() * 0.2)
        .normalize()
      const b = spine[i]
      const tip = b.clone().addScaledVector(dir, len).addScaledVector(up, -len * 0.25 * s)
      const w = 0.011 * (1 - s * 0.5)
      const m1 = b.clone().addScaledVector(dir, len * 0.4).addScaledVector(t, w)
      const m2 = b.clone().addScaledVector(dir, len * 0.4).addScaledVector(t, -w)
      c.copy(dark).lerp(light, 0.35 + rand() * 0.4)
      const ct = c.clone().lerp(light, 0.5)
      push(b, dark)
      push(m1, c)
      push(tip, ct)
      push(b, dark)
      push(tip, ct)
      push(m2, c)
    }
  }
  // Rachis as a thin ribbon.
  for (let i = 0; i < N; i++) {
    const a = spine[i]
    const b = spine[i + 1]
    const w = 0.006 * (1 - i / N)
    const n = new THREE.Vector3(0, 0, w)
    const col = c.copy(dark).lerp(light, 0.2)
    push(a.clone().add(n), col)
    push(b.clone().add(n), col)
    push(b.clone().sub(n), col)
    push(a.clone().add(n), col)
    push(b.clone().sub(n), col)
    push(a.clone().sub(n), col)
  }
  const g = new THREE.BufferGeometry()
  g.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3))
  g.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3))
  g.computeVertexNormals()
  return g
}

function buildTree(spec: TreeSpec, bark: THREE.Material, leaf: THREE.Material, scene: THREE.Scene): Tree {
  const rand = rng(spec.seed)
  const root = new THREE.Group()
  root.position.set(spec.x, GROUND_Y, spec.z)
  const { mesh, top } = trunkMesh(spec.height, spec.lean, bark, rand)
  root.add(mesh)
  const crown = new THREE.Group()
  crown.position.copy(top)
  crown.rotation.y = spec.yaw
  root.add(crown)
  const fronds: Frond[] = []
  const count = 22
  for (let i = 0; i < count; i++) {
    const pivot = new THREE.Group()
    const yaw = i * 2.39996 + rand() * 0.3
    const age = (i % 7) / 6
    // Fronds rise, then arch over: together they make the reference's domed crown.
    const elevation = 1.25 - age * 1.35 + (rand() - 0.5) * 0.2
    const length = spec.reach * (0.85 + rand() * 0.3) * (1 - 0.15 * (1 - age))
    const droop = 0.8 + rand() * 0.5 + age * 0.4
    const m = new THREE.Mesh(frondGeometry(length, elevation, droop, rand, age), leaf)
    pivot.rotation.set(0, yaw, 0)
    pivot.add(m)
    crown.add(pivot)
    fronds.push({
      pivot,
      base: pivot.quaternion.clone(),
      ampX: 0.045 + rand() * 0.03,
      ampZ: 0.045 + rand() * 0.03,
      freqX: 0.32 + rand() * 0.63,
      freqZ: 0.32 + rand() * 0.63,
      phaseX: rand() * 6.28,
      phaseZ: rand() * 6.28,
      noise: rand() * 100,
      vibFreq: 1.5 + rand() * 1.5,
      vibAmp: 0.008 + rand() * 0.01,
    })
  }
  scene.add(root)
  return { root, crownPos: top.clone().add(root.position), crown, fronds, bendX: 0, bendZ: 0, velX: 0, velZ: 0 }
}

export function createPalms(canvas: HTMLCanvasElement, stage: HTMLElement) {
  let renderer: THREE.WebGLRenderer
  try {
    renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'high-performance' })
  } catch {
    return () => {}
  }
  renderer.setClearColor(0x000000, 0)
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  renderer.toneMappingExposure = 1.18
  renderer.outputColorSpace = THREE.SRGBColorSpace

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 100)
  camera.position.set(0, 1.45, 4.8)
  camera.lookAt(0, 1.25, 0)
  scene.add(new THREE.HemisphereLight(0xffffff, 0xb9ab8e, 1.7))
  const sun = new THREE.DirectionalLight(0xfff1dc, 2.4)
  sun.position.set(3, 5, 4)
  scene.add(sun)
  const rim = new THREE.DirectionalLight(0xdfe9ff, 0.8)
  rim.position.set(-4, 2, -3)
  scene.add(rim)

  const barkTex = barkTexture()
  const bark = new THREE.MeshStandardMaterial({ map: barkTex, roughness: 0.9, metalness: 0 })
  const leaf = new THREE.MeshStandardMaterial({ vertexColors: true, side: THREE.DoubleSide, roughness: 0.75, metalness: 0 })
  const trees = TREES.map((s) => buildTree(s, bark, leaf, scene))

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)')
  const euler = new THREE.Euler()
  const q = new THREE.Quaternion()
  const tmp = new THREE.Vector3()
  let elapsed = 0
  let last = performance.now()
  let raf = 0
  let visible = true
  let W = 1
  let H = 1
  const mouse = { x: 0, y: 0, inside: false }

  const resize = () => {
    const r = stage.getBoundingClientRect()
    W = Math.max(1, r.width)
    H = Math.max(1, r.height)
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))
    renderer.setSize(W, H, false)
    camera.aspect = W / H
    // Narrow screens: keep at least the width a 1.25:1 frame would show, so both crowns fit.
    const halfV = Math.tan((34 / 2) * THREE.MathUtils.DEG2RAD)
    const minHalfW = halfV * 1.25
    camera.fov = camera.aspect < 1.25 ? 2 * Math.atan(minHalfW / camera.aspect) * THREE.MathUtils.RAD2DEG : 34
    camera.updateProjectionMatrix()
    kick()
  }

  const frame = (now: number) => {
    raf = 0
    if (!visible || document.hidden) return
    const dt = Math.min(Math.max((now - last) / 1000, 0), 0.05)
    last = now
    const still = reduced.matches
    if (!still) elapsed += dt * 0.78
    const t = elapsed
    const gust = 0.55 + 0.45 * (0.55 * noise2(t * 0.11, 2.7) + 0.3 * noise2(t * 0.27, 8.1) + 0.15 * noise2(t * 0.53, 14.4))

    for (const tree of trees) {
      // Mouse gust: crowns lean away from a nearby pointer (spring f=6, damping 0.7).
      let tx = 0
      let tz = 0
      if (mouse.inside && !still) {
        tmp.copy(tree.crownPos).project(camera)
        const cx = (tmp.x * 0.5 + 0.5) * W
        const cy = (-tmp.y * 0.5 + 0.5) * H
        const dx = mouse.x - cx
        const dy = mouse.y - cy
        const radius = 280
        const fall = Math.max(0, 1 - Math.hypot(dx, dy) / radius)
        tz = (dx / radius) * fall * 0.06
        tx = (-dy / radius) * fall * 0.03
      }
      const f = 6
      const damp = 0.7
      tree.velZ += (f * f * (tz - tree.bendZ) - 2 * damp * f * tree.velZ) * dt
      tree.velX += (f * f * (tx - tree.bendX) - 2 * damp * f * tree.velX) * dt
      tree.bendZ += tree.velZ * dt
      tree.bendX += tree.velX * dt
      tree.root.rotation.set(tree.bendX, 0, tree.bendZ)
      // The crown follows the lean a little further, like fronds catching the gust.
      tree.crown.rotation.set(tree.bendX * 1.5, tree.crown.rotation.y, tree.bendZ * 1.5)

      for (const fr of tree.fronds) {
        const n = 0.58
        const s = noise2(t * n + fr.noise, fr.phaseX)
        const c = noise2(fr.phaseZ, t * n * 0.7 + fr.noise)
        const l = noise2(t * n * 0.35 + fr.phaseX, fr.noise * 0.5)
        const u = noise2(t * n * 1.4 + fr.noise * 0.3, fr.phaseZ * 1.7)
        const d = 0.7 + 0.3 * noise2(fr.noise * 0.08 + t * 0.19, fr.phaseX)
        const sx = s * 0.45 + u * 0.2 + Math.sin(t * fr.freqX + fr.phaseX) * 0.22 + Math.sin(t * fr.freqX * 0.618 + fr.phaseX * 1.3) * 0.13
        const sz = c * 0.45 + u * 0.15 + Math.sin(t * fr.freqZ + fr.phaseZ) * 0.22 + Math.sin(t * fr.freqZ * 0.73 + fr.phaseZ * 0.9) * 0.18
        const vib = Math.sin(t * fr.vibFreq + fr.phaseX) * fr.vibAmp + l * fr.vibAmp * 0.7
        const h = gust * d
        // Fronds lie along local +X: pitch (Z) and swing (Y) carry the sway, roll (X) stays small.
        const pitch = sx * fr.ampX * h + vib
        const swing = sz * fr.ampZ * h + vib * 0.7
        const roll = (s * 0.6 + u * 0.4) * fr.ampX * 0.18 * h
        euler.set(roll, swing, pitch)
        q.setFromEuler(euler)
        fr.pivot.quaternion.copy(fr.base).multiply(q)
      }
    }
    renderer.render(scene, camera)
    const settling = trees.some((tr) => Math.abs(tr.velX) + Math.abs(tr.velZ) + Math.abs(tr.bendX) + Math.abs(tr.bendZ) > 1e-4)
    if (!still || settling) raf = requestAnimationFrame(frame)
  }

  function kick() {
    if (!raf && visible && !document.hidden) {
      last = performance.now()
      raf = requestAnimationFrame(frame)
    }
  }

  const ac = new AbortController()
  const opts = { signal: ac.signal }
  stage.addEventListener(
    'pointermove',
    (e) => {
      const r = stage.getBoundingClientRect()
      mouse.x = e.clientX - r.left
      mouse.y = e.clientY - r.top
      mouse.inside = e.pointerType === 'mouse'
      if (mouse.inside && !reduced.matches) kick()
    },
    opts,
  )
  stage.addEventListener('pointerleave', () => ((mouse.inside = false), kick()), opts)
  reduced.addEventListener('change', kick, opts)
  document.addEventListener('visibilitychange', kick, opts)
  const ro = new ResizeObserver(resize)
  ro.observe(stage)
  const io = new IntersectionObserver((en) => {
    visible = en.some((x) => x.isIntersecting)
    if (visible) kick()
  })
  io.observe(stage)
  resize()

  return () => {
    cancelAnimationFrame(raf)
    raf = 0
    ac.abort()
    ro.disconnect()
    io.disconnect()
    scene.traverse((o) => {
      if (o instanceof THREE.Mesh) o.geometry.dispose()
    })
    bark.dispose()
    leaf.dispose()
    barkTex.dispose()
    renderer.dispose()
  }
}
