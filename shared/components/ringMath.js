// Geometry helpers shared by the hash-ring diagram components.
// Positions run clockwise from the top (position 0 at 12 o'clock).

export const SERVER_COLORS = {
  S0: '#7dd3fc',
  S1: '#5eead4',
  S2: '#f4c14a',
  S3: '#d8b4fe',
  S4: '#fb923c',
  S5: '#34d399',
}

export function angleOf(pos, max) {
  return ((pos % max) / max) * Math.PI * 2
}

export function pointOn(ring, pos, radius) {
  const a = angleOf(pos, ring.max)
  return [ring.cx + radius * Math.sin(a), ring.cy - radius * Math.cos(a)]
}

// Clockwise distance in ring positions from `from` to `to` (0..max).
export function cwSpan(from, to, max) {
  return (((to - from) % max) + max) % max
}

export function arcPath(ring, from, to, radius) {
  const span = cwSpan(from, to, ring.max)
  const [x1, y1] = pointOn(ring, from, radius)
  const [x2, y2] = pointOn(ring, from + span, radius)
  const large = span > ring.max / 2 ? 1 : 0
  return `M${x1.toFixed(2)} ${y1.toFixed(2)} A${radius} ${radius} 0 ${large} 1 ${x2.toFixed(2)} ${y2.toFixed(2)}`
}
