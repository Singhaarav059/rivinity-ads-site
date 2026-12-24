'use client'

import { useSyncExternalStore } from 'react'

// The breakpoint where every pub-new section stops pinning and stacks (matches pub-new.css).
const Q = '(max-width: 899px), (max-aspect-ratio: 10/11)'

const subscribe = (cb: () => void) => {
  const mq = matchMedia(Q)
  mq.addEventListener('change', cb)
  return () => mq.removeEventListener('change', cb)
}

/** True on phones and portrait screens, where the sections are stacked and static. */
export function useNarrow() {
  return useSyncExternalStore(
    subscribe,
    () => matchMedia(Q).matches,
    () => false,
  )
}
