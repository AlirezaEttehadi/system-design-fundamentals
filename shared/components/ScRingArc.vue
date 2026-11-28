<script setup>
// Clockwise arc on a ScRing: ownership range (wide, translucent) or lookup path (thin, with arrow).
// `from` -> `to` always travels clockwise and wraps past the end of the ring.
import { computed, inject } from 'vue'
import { angleOf, arcPath, cwSpan, pointOn } from './ringMath.js'

const props = defineProps({
  from: { type: Number, required: true },
  to: { type: Number, required: true },
  color: { type: String, default: '#f4c14a' },
  width: { type: Number, default: 6 },
  opacity: { type: Number, default: 1 },
  rOff: { type: Number, default: 0 }, // radial offset from the ring track
  gapStart: { type: Number, default: 0 }, // px trimmed from the start
  gapEnd: { type: Number, default: 0 }, // px trimmed from the end
  arrow: Boolean,
  dashed: Boolean,
  label: String,
  labelR: { type: Number, default: -30 }, // label radius offset from the ring track
  labelSize: { type: Number, default: 11 },
  labelColor: String,
})

const ring = inject('scRing')

const geo = computed(() => {
  const radius = ring.r + props.rOff
  const span = cwSpan(props.from, props.to, ring.max) || ring.max
  const gs = ((props.gapStart / radius) / (Math.PI * 2)) * ring.max
  const ge = ((props.gapEnd / radius) / (Math.PI * 2)) * ring.max
  const start = props.from + gs
  const end = props.from + span - ge
  const headLen = props.arrow ? 11 : 0
  const gh = ((headLen * 0.8 / radius) / (Math.PI * 2)) * ring.max
  const lineEnd = props.arrow ? end - gh : end
  const d = arcPath(ring, start, lineEnd, radius)

  let head = null
  if (props.arrow) {
    const a = angleOf(end, ring.max)
    const [tx, ty] = pointOn(ring, end, radius)
    const dx = Math.cos(a)
    const dy = Math.sin(a)
    const bx = tx - dx * headLen
    const by = ty - dy * headLen
    const w = headLen * 0.55
    head = `${tx},${ty} ${bx - dy * w},${by + dx * w} ${bx + dy * w},${by - dx * w}`
  }

  const mid = props.from + span / 2
  const [lx, ly] = pointOn(ring, mid, ring.r + props.labelR)
  return { d, head, lx, ly }
})
</script>

<template>
  <g class="sc-ring-arc" :opacity="opacity">
    <path
      :d="geo.d" fill="none" :stroke="color" :stroke-width="width"
      :stroke-linecap="arrow ? 'round' : 'butt'"
      :stroke-dasharray="dashed ? '6 5' : undefined"
    />
    <polygon v-if="geo.head" :points="geo.head" :fill="color" />
    <text
      v-if="label" :x="geo.lx" :y="geo.ly + labelSize * 0.35" text-anchor="middle"
      :style="{ fontSize: (labelSize) + 'px' }" font-weight="700" :fill="labelColor || color"
    >{{ label }}</text>
  </g>
</template>
