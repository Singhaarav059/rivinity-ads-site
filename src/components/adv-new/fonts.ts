import { Bricolage_Grotesque, Figtree } from 'next/font/google'

// The reference's own pair: Bricolage Grotesque (with optical sizes) and Figtree.
const display = Bricolage_Grotesque({ subsets: ['latin'], variable: '--an-display', axes: ['opsz'] })
const text = Figtree({ subsets: ['latin'], variable: '--an-text' })

export const anFonts = `${display.variable} ${text.variable}`
