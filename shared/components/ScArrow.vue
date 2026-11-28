<script setup>
// SVG arrow with a computed head. Use either x1/y1/x2/y2 (node centres, trimmed by `gap`)
// or `points` for an elbow path ([[x, y], ...]); the head is drawn on the last point.
import { computed } from 'vue'

const props = defineProps({
  x1: Number,
  y1: Number,
  x2: Number,
  y2: Number,
  points: Array,
  color: { type: String, default: '#6d829b' },
  gap: { type: Number, default: 0 },
  gap1: Number,
  gap2: Number,
  dashed: Boolean,
  flow: Boolean, // animate dashes in the direction of travel
  both: Boolean,
  noHead: Boolean,
  width: { type: Number, default: 2.5 },
  label: String,
  lx: { type: Number, default: 0 }, // label offset from the midpoint
  ly: { type: Number, default: -10 },
  labelColor: String,
  labelSize: { type: Number, default: 15 },
  head: { type: Number, default: 10 },
})

const geo = computed(() => {
  const pts = (props.points ?? [[props.x1, props.y1], [props.x2, props.y2]]).map(p => [...p])
  const n = pts.length
  const trim = (a, b, g) => {
    const dx = b[0] - a[0]
    const dy = b[1] - a[1]
    const len = Math.hypot(dx, dy) || 1
    return [dx / len, dy / len, g]
  }
  // trim start
  const g1 = props.gap1 ?? props.gap
  const g2 = props.gap2 ?? props.gap
  const [sux, suy] = trim(pts[0], pts[1])
  pts[0] = [pts[0][0] + sux * g1, pts[0][1] + suy * g1]
  const [eux, euy] = trim(pts[n - 2], pts[n - 1])
  pts[n - 1] = [pts[n - 1][0] - eux * g2, pts[n - 1][1] - euy * g2]

  const h = props.head
  const w = h * 0.55
  const head = (t, dx, dy) => {
    const bx = t[0] - dx * h
    const by = t[1] - dy * h
    return `${t[0]},${t[1]} ${bx - dy * w},${by + dx * w} ${bx + dy * w},${by - dx * w}`
  }
  const tip = pts[n - 1]
  const start = pts[0]
  const line = pts.map(p => [...p])
  if (!props.noHead) line[n - 1] = [tip[0] - eux * h * 0.8, tip[1] - euy * h * 0.8]
  if (props.both) line[0] = [start[0] + sux * h * 0.8, start[1] + suy * h * 0.8]

  // label anchor: midpoint of the longest segment
  let best = 0
  let bi = 0
  for (let i = 0; i < n - 1; i++) {
    const l = Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
    if (l > best) { best = l; bi = i }
  }
  return {
    d: line.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' '),
    headEnd: props.noHead ? null : head(tip, eux, euy),
    headStart: props.both ? head(start, -sux, -suy) : null,
    mx: (pts[bi][0] + pts[bi + 1][0]) / 2,
    my: (pts[bi][1] + pts[bi + 1][1]) / 2,
  }
})
</script>

<template>
  <g class="sc-arrow">
    <path
      :d="geo.d" fill="none" :stroke="color" :stroke-width="width"
      stroke-linecap="round" stroke-linejoin="round"
      :stroke-dasharray="dashed || flow ? '7 6' : undefined"
      :class="flow ? 'sc-flow' : ''"
    />
    <polygon v-if="geo.headEnd" :points="geo.headEnd" :fill="color" />
    <polygon v-if="geo.headStart" :points="geo.headStart" :fill="color" />
    <text
      v-if="label" :x="geo.mx + lx" :y="geo.my + ly" text-anchor="middle"
      :style="{ fontSize: labelSize + 'px' }" font-weight="600" :fill="labelColor || color"
    >{{ label }}</text>
  </g>
</template>

<style>
.sc-flow {
  animation: sc-dash 1s linear infinite;
}
@keyframes sc-dash {
  to { stroke-dashoffset: -13; }
}
</style>
