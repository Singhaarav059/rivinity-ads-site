import type { ButtonHTMLAttributes } from 'react'
import Link from 'next/link'
import type { LinkProps } from 'next/link'

type ButtonVariant = 'primary' | 'secondary' | 'outline' | 'ghost'

type ButtonProps = ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: ButtonVariant
}

const baseStyles =
  'inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-lg px-5 py-2.5 text-sm font-semibold transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[var(--ra-violet,_#2f7554)] focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 motion-reduce:transition-none'

const variantStyles: Record<ButtonVariant, string> = {
  primary: 'bg-[var(--ra-cta,_#1f3d33)] text-[#fffdf8] hover:bg-[var(--ra-cta-hover,_#2b5145)]',
  secondary: 'bg-[var(--ra-cta,_#1f3d33)] text-[#fffdf8] hover:bg-[var(--ra-cta-hover,_#2b5145)]',
  outline: 'border border-black/10 bg-white text-[var(--ra-ink,_#17211c)] hover:bg-[var(--ra-soft,_#efe9da)]',
  ghost: 'text-[var(--ra-ink-secondary,_#46544b)] hover:bg-[var(--ra-soft,_#efe9da)]',
}

const linkBaseStyles =
  'inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-lg px-5 py-2.5 text-sm font-semibold transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[var(--ra-violet,_#2f7554)] focus-visible:ring-offset-2 motion-reduce:transition-none'

export function Button({
  variant = 'primary',
  className = '',
  ...props
}: ButtonProps) {
  return (
    <button
      className={`ra-btn ${baseStyles} ${variantStyles[variant]} ${className}`}
      data-variant={variant}
      {...props}
    />
  )
}

type ButtonLinkProps = LinkProps & {
  variant?: ButtonVariant
  className?: string
  children: React.ReactNode
}

export function ButtonLink({
  variant = 'primary',
  className = '',
  ...props
}: ButtonLinkProps) {
  return (
    <Link
      className={`ra-btn ${linkBaseStyles} ${variantStyles[variant]} ${className}`}
      data-variant={variant}
      {...props}
    />
  )
}
