import type { HTMLAttributes } from 'react'

type BadgeTone = 'neutral' | 'brand' | 'success' | 'warning' | 'danger'

type BadgeProps = HTMLAttributes<HTMLSpanElement> & {
  tone?: BadgeTone
}

const toneStyles: Record<BadgeTone, string> = {
  neutral: 'bg-[var(--ra-soft,_#efe9da)] text-[var(--ra-ink,_#17211c)]',
  brand: 'bg-[var(--ra-soft,_#efe9da)] text-[var(--ra-ink,_#17211c)]',
  success: 'bg-[var(--ra-mint,_#c99b3f)] text-[var(--ra-ink,_#17211c)]',
  warning: 'bg-[var(--ra-soft,_#efe9da)] text-[var(--ra-violet,_#2f7554)]',
  danger: 'bg-[var(--ra-dark,_#17211c)] text-white',
}

export function Badge({ tone = 'neutral', className = '', ...props }: BadgeProps) {
  return (
    <span
      data-tone={tone}
      className={`ra-badge inline-flex items-center rounded-full px-2.5 py-0.5 text-sm font-medium ${toneStyles[tone]} ${className}`}
      {...props}
    />
  )
}
