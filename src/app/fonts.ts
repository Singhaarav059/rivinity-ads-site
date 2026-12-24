import localFont from 'next/font/local'

// The same two files the public pages use (public/media).
export const bricolage = localFont({ src: '../../public/media/bricolage-grotesque-latin-opsz.woff2', variable: '--font-bricolage', weight: '200 800', display: 'swap' })
export const figtree = localFont({ src: '../../public/media/figtree-latin-wght-normal.woff2', variable: '--font-figtree', weight: '300 900', display: 'swap' })
