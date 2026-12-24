'use client'

import { useEffect, useRef, useState } from 'react'
import { homeStackWidgets as W } from '@/data/home'
import { reduced } from '@/components/reel/kit'
import './stack-widgets.css'

type Kind = keyof typeof W

const inr = (n: number, dp = 0) => '₹' + n.toLocaleString('en-IN', { minimumFractionDigits: dp, maximumFractionDigits: dp })

/**
 * `on` follows the card's data-on attribute (AudienceStack sets it when the card
 * reaches the front and clears it when you scroll back above it), so each object
 * plays as its card arrives and resets like the old diagrams did.
 */
function useCardOn(ref: React.RefObject<HTMLElement | null>) {
  const [on, setOn] = useState(false)
  useEffect(() => {
    const item = ref.current?.closest('.adv-stack__item')
    if (!item) return
    const sync = () => setOn(item.hasAttribute('data-on'))
    sync()
    const mo = new MutationObserver(sync)
    mo.observe(item, { attributes: true, attributeFilter: ['data-on'] })
    return () => mo.disconnect()
  }, [ref])
  return on
}

/**
 * Counts the text of `el` from 0 to `to` over `ms`, starting `delay` ms after `on`.
 * It writes the text node directly, so a count costs no React renders. The element
 * is rendered with the final amount, so the server HTML (and a page without JS)
 * shows the real figure; with reduced motion it stays there.
 */
function useCountText(el: React.RefObject<SVGTextElement | null>, on: boolean, to: number, fmt: (n: number) => string, ms = 1100, delay = 0) {
  useEffect(() => {
    const t = el.current
    if (!t) return
    if (reduced()) {
      t.textContent = fmt(to)
      return
    }
    if (!on) {
      t.textContent = fmt(0)
      return
    }
    let raf = 0
    const t0 = performance.now() + delay
    const tick = (now: number) => {
      const p = Math.min(1, Math.max(0, (now - t0) / ms))
      t.textContent = fmt(to * (1 - Math.pow(1 - p, 3)))
      if (p < 1) raf = requestAnimationFrame(tick)
    }
    raf = requestAnimationFrame(tick)
    return () => cancelAnimationFrame(raf)
  }, [el, on, to, fmt, ms, delay])
}
const whole = (n: number) => inr(Math.round(n))
const paise = (n: number) => inr(n, 2)

/* Barcode widths (px) for the pass stub: a fixed pattern, not a real code. */
const BARS = [3, 1.5, 4, 2, 5, 1.5, 3, 2, 4, 1.5, 3, 5, 2, 3, 1.5]

/** Advertisers: a campaign boarding pass. */
function Pass({ on }: { on: boolean }) {
  const d = W.radius
  const amount = useRef<SVGTextElement>(null)
  useCountText(amount, on, d.budget, whole, 1000, 900)
  let x = 318
  return (
    <svg viewBox="0 0 560 330" className="sw__svg">
      <g className="sw-pass">
        <g transform="translate(64 72) rotate(-4)">
          <rect className="sw-paper" width="432" height="180" rx="18" />
          <path className="sw-perf" d="M300 0V180" />
          <circle className="sw-notch" cx="300" cy="0" r="10" />
          <circle className="sw-notch" cx="300" cy="180" r="10" />
          <text className="sw-mono sw-k" x="24" y="34">
            {d.kicker}
          </text>
          {/* the marker loop sits behind the city, like a highlighter */}
          <path className="sw-marker" pathLength={1} d="M14 60C40 40 220 38 236 62C252 88 210 112 120 112C40 112 6 96 14 60Z" />
          <text className="sw-city" x="24" y="96">
            {d.city.split('').map((ch, i) => (
              <tspan key={i} style={{ ['--d' as string]: `${0.35 + i * 0.07}s` }}>
                {ch}
              </tspan>
            ))}
          </text>
          <text className="sw-mono sw-line" x="24" y="132">
            {d.line}
          </text>
          <text className="sw-mono sw-k" x="318" y="34">
            {d.budgetLabel}
          </text>
          <text ref={amount} className="sw-amount" x="318" y="70">
            {whole(d.budget)}
          </text>
          <g className="sw-bars">
            {BARS.map((w, i) => {
              const bx = x
              x += w + 3
              return <rect key={i} x={bx} y="94" width={w} height="40" style={{ ['--d' as string]: `${1 + i * 0.04}s` }} />
            })}
          </g>
          <g className="sw-stamp sw-stamp--set" transform="translate(372 154) rotate(-12)">
            <g className="sw-stamp__in">
              <rect x="-36" y="-15" width="72" height="28" rx="5" />
              <text y="5">{d.stamp}</text>
            </g>
          </g>
        </g>
      </g>
    </svg>
  )
}

/** Publishers: a payout slip printing out of a slot. */
function Receipt({ on }: { on: boolean }) {
  const d = W.variants
  const balance = useRef<SVGTextElement>(null)
  useCountText(balance, on, d.balance, paise, 1100, 700)
  const rows: [string, string][] = [[d.balanceLabel, paise(d.balance)], ...d.rows]
  return (
    <svg viewBox="0 0 560 330" className="sw__svg">
      <defs>
        <clipPath id="sw-receipt-clip">
          <rect x="140" y="48" width="280" height="282" />
        </clipPath>
      </defs>
      <g clipPath="url(#sw-receipt-clip)">
        <g className="sw-feed">
          <path
            className="sw-paper"
            d="M172 40H388V270l-12 8-12-8-12 8-12-8-12 8-12-8-12 8-12-8-12 8-12-8-12 8-12-8-12 8-12-8-12 8-12-8-12 8-12-8z"
          />
          <text className="sw-mono sw-k" x="280" y="84" textAnchor="middle">
            {d.kicker}
          </text>
          <path className="sw-rule" d="M192 98H368" />
          {rows.map(([k, v], i) => (
            <g key={k} className="sw-row" style={{ ['--d' as string]: `${0.55 + i * 0.18}s` }}>
              <text className="sw-mono sw-cell" x="192" y={128 + i * 28}>
                {k}
              </text>
              <text
                ref={i === 0 ? balance : undefined}
                className={`sw-mono sw-cell${i === 0 ? ' sw-cell--b' : ''}`}
                x="368"
                y={128 + i * 28}
                textAnchor="end"
              >
                {v}
              </text>
            </g>
          ))}
          <path className="sw-rule" d="M192 204H368" />
          <text className="sw-mono sw-k" x="192" y="238">
            {d.payLabel}
          </text>
        </g>
      </g>
      <rect className="sw-slot" x="150" y="32" width="260" height="22" rx="11" />
      <rect className="sw-slot__gap" x="164" y="40" width="232" height="6" rx="3" />
      <g className="sw-stamp sw-stamp--upi" transform="translate(320 236) rotate(-14)">
        <g className="sw-stamp__in">
          <circle r="30" />
          <circle r="23" className="sw-stamp__inner" />
          <text y="6">{d.stamp}</text>
        </g>
      </g>
    </svg>
  )
}

/** Creative teams: a phone cycling the ad formats beside a pencil checklist. */
function Phone({ on }: { on: boolean }) {
  const d = W.funnel
  const [fmt, setFmt] = useState(0)
  const svg = useRef<SVGSVGElement>(null)
  const [seen, setSeen] = useState(false)
  // only loop while the phone is actually on screen
  useEffect(() => {
    const el = svg.current
    if (!el) return
    const io = new IntersectionObserver((es) => setSeen(es[es.length - 1].isIntersecting))
    io.observe(el)
    return () => io.disconnect()
  }, [])
  // the phone steps through the formats while the card is in front and in view
  useEffect(() => {
    if (!on || reduced()) {
      setFmt(0)
      return
    }
    if (!seen) return
    const id = window.setInterval(() => setFmt((f) => (f + 1) % d.formats.length), 1800)
    return () => window.clearInterval(id)
  }, [on, seen, d.formats.length])
  return (
    <svg ref={svg} viewBox="0 0 560 330" className="sw__svg" data-fmt={fmt}>
      <rect className="sw-phone" x="96" y="26" width="150" height="270" rx="26" />
      <rect className="sw-paper sw-paper--flat" x="104" y="34" width="134" height="254" rx="20" />
      <rect className="sw-phone" x="148" y="42" width="46" height="8" rx="4" />
      {/* native: headline lines, image, text */}
      <g className="sw-fmt sw-fmt--0">
        <rect className="sw-ghost" x="116" y="66" width="110" height="10" rx="5" />
        <rect className="sw-ghost" x="116" y="84" width="80" height="10" rx="5" />
        <rect className="sw-ad" x="116" y="106" width="110" height="92" rx="10" />
        <text className="sw-adtag" x="122" y="192">
          {d.sponsored}
        </text>
        <rect className="sw-ink" x="116" y="208" width="96" height="9" rx="4" />
        <rect className="sw-ghost" x="116" y="224" width="70" height="9" rx="4" />
      </g>
      {/* display: a banner block with a button */}
      <g className="sw-fmt sw-fmt--1">
        <rect className="sw-ad" x="116" y="90" width="110" height="128" rx="10" />
        <rect className="sw-ink" x="128" y="194" width="52" height="14" rx="7" />
        <rect className="sw-ghost" x="116" y="230" width="90" height="9" rx="4" />
      </g>
      {/* video: 16:9 frame with a play mark */}
      <g className="sw-fmt sw-fmt--2">
        <rect className="sw-phone" x="112" y="112" width="118" height="68" rx="8" />
        <path className="sw-play" d="M163 132v28l24-14z" />
        <rect className="sw-ghost" x="116" y="194" width="100" height="9" rx="4" />
        <rect className="sw-ghost" x="116" y="210" width="70" height="9" rx="4" />
      </g>
      <g>
        {d.formats.map((f, i) => (
          <text key={f} className={`sw-tab${i === fmt ? ' is-on' : ''}`} x={104 + i * 64} y="318">
            {f.toUpperCase()}
          </text>
        ))}
        <rect className="sw-tabbar" x="104" y="324" width="46" height="3" rx="1.5" />
      </g>
      <g transform="translate(296 64)">
        <text className="sw-mono sw-k">{d.kicker}</text>
        {d.checks.map((c, i) => (
          <g key={c} style={{ ['--d' as string]: `${0.45 + i * 0.32}s` }}>
            <rect className="sw-box" x="0" y={26 + i * 48} width="22" height="22" rx="4" />
            <path className="sw-tick" pathLength={1} d={`M2 ${38 + i * 48}l8 9l14-18`} />
            <text className="sw-check" x="34" y={44 + i * 48}>
              {c}
            </text>
          </g>
        ))}
        <path className="sw-marker sw-marker--late" pathLength={1} d="M30 200C72 212 150 208 200 198" />
      </g>
    </svg>
  )
}

/** Teams that report: a report feeding out of a printer bar. */
function Printout() {
  const d = W.reports
  return (
    <svg viewBox="0 0 560 330" className="sw__svg">
      <defs>
        <clipPath id="sw-print-clip">
          <rect x="130" y="58" width="300" height="272" />
        </clipPath>
      </defs>
      <g clipPath="url(#sw-print-clip)">
        <g className="sw-feed">
          <rect className="sw-paper" x="150" y="50" width="260" height="232" />
          <text className="sw-mono sw-k" x="170" y="94">
            {d.kicker}
          </text>
          {/* marker loop around the CTR, behind the figures */}
          <path className="sw-marker sw-marker--loop" pathLength={1} d="M330 186C352 178 398 180 400 196C402 212 356 214 334 206" />
          {d.rows.map(([k, v], i) => (
            <g key={k} className="sw-row" style={{ ['--d' as string]: `${0.5 + i * 0.2}s` }}>
              <path className="sw-rule" d={`M170 ${110 + i * 30}H390`} />
              <text className="sw-mono sw-cell" x="170" y={132 + i * 30}>
                {k}
              </text>
              <text className="sw-mono sw-cell sw-cell--b" x="390" y={132 + i * 30} textAnchor="end">
                {v}
              </text>
            </g>
          ))}
        </g>
      </g>
      <rect className="sw-slot" x="120" y="38" width="320" height="34" rx="10" />
      <rect className="sw-slot__gap" x="138" y="52" width="284" height="6" rx="3" />
      <circle className="sw-led" cx="416" cy="55" r="4" />
      <g className="sw-stamp sw-stamp--tag" transform="translate(408 250) rotate(8)">
        <g className="sw-stamp__in">
          <rect x="-10" y="-14" width="76" height="40" />
          <text x="28" y="12">
            {d.tag}
          </text>
        </g>
      </g>
    </svg>
  )
}

/** One crafted console object for a home "four ways in" card, picked by the card's diagram kind. */
export function StackWidget({ kind }: { kind: Kind }) {
  const ref = useRef<HTMLDivElement>(null)
  const on = useCardOn(ref)
  return (
    <div ref={ref} className={`sw${on ? ' is-on' : ''}`} aria-hidden="true">
      {kind === 'radius' && <Pass on={on} />}
      {kind === 'variants' && <Receipt on={on} />}
      {kind === 'funnel' && <Phone on={on} />}
      {kind === 'reports' && <Printout />}
    </div>
  )
}
