'use client'

import { useRef, useState, type CSSProperties } from 'react'
import Link from 'next/link'
import { ArrowRight } from 'lucide-react'
import { ready, READY_TONES } from './data'
import { clamp, isReduced, useHeld } from './held'

/** One small drawn object per step, in the reference's kit style (grey until reached). */
function Kit({ i }: { i: number }) {
  switch (i) {
    case 0: // brief: a written page
      return (
        <g>
          <path className="an-k-paper" d="M-20 -80h30l10 10v68h-40z" />
          <path className="an-k-tint" d="M10 -80v10h10z" />
          <rect className="an-k-tone" x="-14" y="-68" width="18" height="8" rx="1.5" />
          <path className="an-k-l an-k-fine" d="M-14 -50h26M-14 -42h26M-14 -34h20M-14 -26h24M-14 -18h14" />
        </g>
      )
    case 1: // creative: two variants
      return (
        <g>
          <rect className="an-k-tint" x="-30" y="-74" width="38" height="54" rx="3" transform="rotate(-8 -11 -47)" />
          <rect className="an-k-paper" x="-10" y="-66" width="38" height="58" rx="3" />
          <rect className="an-k-tone" x="-5" y="-61" width="28" height="22" rx="2" />
          <path className="an-k-l an-k-fine" d="M-5 -31h28M-5 -24h18M-5 -17h22" />
        </g>
      )
    case 2: // targeting: a pin and its radius
      return (
        <g>
          <ellipse className="an-k-tint" cx="0" cy="-8" rx="38" ry="9" />
          <ellipse className="an-k-paper" cx="0" cy="-8" rx="20" ry="4.5" />
          <path className="an-k-tone" d="M0 -10c-12 -16 -18 -26 -18 -38a18 18 0 0 1 36 0c0 12 -6 22 -18 38z" />
          <circle className="an-k-paper" cx="0" cy="-48" r="7" />
        </g>
      )
    case 3: // budget: a stack of coins
      return (
        <g>
          {[0, 1, 2, 3].map((k) => (
            <g key={k} transform={`translate(${k % 2 ? 3 : -3} ${-12 * k})`}>
              <path className="an-k-tone" d="M-22 -14v8a22 7 0 0 0 44 0v-8z" />
              <ellipse className="an-k-tint" cx="0" cy="-14" rx="22" ry="7" />
            </g>
          ))}
          <path className="an-k-l an-k-thick" d="M-6 -62h12M-6 -57h12M-6 -62c10 0 10 9 0 9l8 8" transform="translate(0 4)" />
        </g>
      )
    case 4: // pre-flight: a checklist
      return (
        <g>
          <rect className="an-k-paper" x="-22" y="-76" width="44" height="72" rx="4" />
          <rect className="an-k-ink" x="-9" y="-80" width="18" height="8" rx="2" />
          {[0, 1, 2, 3].map((k) => (
            <g key={k} transform={`translate(0 ${16 * k})`}>
              <rect className="an-k-tint" x="-15" y="-64" width="9" height="9" rx="1.5" />
              <path className="an-k-tone-l" d="M-13.5 -59.5l2.5 2.5 5 -6" />
              <path className="an-k-l an-k-fine" d="M-1 -59.5h15" />
            </g>
          ))}
        </g>
      )
    case 5: // approval: a stamp over its mark
      return (
        <g>
          <rect className="an-k-tint" x="-30" y="-10" width="60" height="8" rx="2" />
          <path className="an-k-tone" d="M-20 -22h40v10h-40z" />
          <path className="an-k-paper" d="M-6 -50h12l4 28h-20z" />
          <circle className="an-k-ink" cx="0" cy="-58" r="10" />
        </g>
      )
    default: // live: results coming in
      return (
        <g>
          <rect className="an-k-paper" x="-30" y="-70" width="60" height="66" rx="4" />
          <rect className="an-k-tint" x="-22" y="-36" width="10" height="24" rx="1.5" />
          <rect className="an-k-tone" x="-5" y="-50" width="10" height="38" rx="1.5" />
          <rect className="an-k-tint" x="12" y="-28" width="10" height="16" rx="1.5" />
          <path className="an-k-l an-k-fine" d="M-22 -58l14 -4 12 6 18 -8" />
        </g>
      )
  }
}

/**
 * 3. Copied from decignal's "Ready for a Baseline when these are true":
 * a sheet rides the rail; each step it passes is ticked, coloured in and
 * counted on the end card, which turns green when all are done.
 */
export function Ready() {
  const sec = useRef<HTMLElement>(null)
  const [r, setR] = useState(0)
  const n = ready.items.length
  useHeld(sec, (p) => {
    const e = isReduced() ? 1 : p
    const l = n * clamp(e / 0.8)
    sec.current?.style.setProperty('--rd', clamp(l / n).toFixed(4))
    setR(Math.min(n, Math.floor(l + 0.15)))
  })
  const done = r >= n

  return (
    <section ref={sec} className="an-ready" aria-labelledby="an-ready-h" data-done={done ? '' : undefined}>
      <div className="an-stage">
        <h2 id="an-ready-h">
          {ready.lines[0]} <span>{ready.lines[1]}</span>
        </h2>
        <div className="an-rd">
          <div className="an-rd-track">
            <ol className="an-rd-line">
              {ready.items.map((it, a) => (
                <li
                  key={it.key}
                  data-on={a < r ? '' : undefined}
                  data-now={a === r - 1 && !done ? '' : undefined}
                  style={{ '--tone': READY_TONES[a] } as CSSProperties}
                >
                  <svg className="an-rd-kit" viewBox="-50 -90 100 92" aria-hidden>
                    <Kit i={a} />
                  </svg>
                  <span className="an-rd-dot" aria-hidden />
                  <strong>{it.label}</strong>
                  <span className="an-rd-text">{it.text}</span>
                </li>
              ))}
            </ol>
            <span className="an-rd-sheet" aria-hidden>
              <svg viewBox="-12 -15 24 30">
                <rect x={-10} y={-13} width={20} height={26} rx={2.5} />
                <path d="M-5 -5h10M-5 0h10M-5 5h6" />
              </svg>
            </span>
          </div>
          <div className="an-rd-end" data-on={done ? '' : undefined}>
            <span className="an-rd-six" aria-hidden>
              {READY_TONES.slice(0, n).map((t, a) => (
                <i key={t} data-on={a < r ? '' : undefined} style={{ '--tone': t } as CSSProperties} />
              ))}
            </span>
            <span className="an-rd-lamp" aria-hidden />
            <strong>{ready.done}</strong>
            <Link className="an-btn" href={ready.cta.href}>
              {ready.cta.label}
              <ArrowRight aria-hidden size={16} strokeWidth={2} />
            </Link>
          </div>
        </div>
      </div>
    </section>
  )
}
