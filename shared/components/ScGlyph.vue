<script setup>
// SVG node used inside the Scalability deck diagrams.
// Place it inside an <svg>; (x, y) is the centre of the icon tile.
import { computed } from 'vue'

const props = defineProps({
  kind: { type: String, default: 'app' }, // user | lb | app | db | cache | queue | worker | storage
  x: { type: Number, default: 0 },
  y: { type: Number, default: 0 },
  label: String,
  sub: String,
  scale: { type: Number, default: 1 },
  state: { type: String, default: 'normal' }, // normal | hot | dim | ok
  dashed: Boolean,
  labelPos: { type: String, default: 'below' }, // below | above | none
  labelSize: { type: Number, default: 17 },
})

const COLORS = {
  user: '#7dd3fc',
  lb: '#5eead4',
  app: '#a5b4fc',
  db: '#f4c14a',
  cache: '#fb7185',
  queue: '#d8b4fe',
  worker: '#34d399',
  storage: '#fb923c',
}

const color = computed(() => {
  if (props.state === 'hot') return '#ef4444'
  return COLORS[props.kind] || '#94a3b8'
})
const half = 28
const labelY = computed(() => (props.labelPos === 'above' ? -half * props.scale - 12 : half * props.scale + 22))
</script>

<template>
  <g
    class="sc-glyph"
    :class="`sc-${state}`"
    :transform="`translate(${x} ${y})`"
    :style="{ opacity: state === 'dim' ? 0.35 : 1 }"
  >
    <g :transform="`scale(${scale})`">
      <rect
        :x="-half" :y="-half" :width="half * 2" :height="half * 2" rx="12"
        :fill="color" fill-opacity="0.13" :stroke="color" stroke-width="2"
        :stroke-dasharray="dashed ? '6 4' : undefined"
      />
      <g :stroke="color" :fill="color" fill-opacity="0.18" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
        <!-- user -->
        <template v-if="kind === 'user'">
          <circle cx="0" cy="-8" r="7.5" />
          <path d="M-14 17 a14 12 0 0 1 28 0 z" />
        </template>
        <!-- load balancer -->
        <template v-else-if="kind === 'lb'">
          <circle cx="-14" cy="0" r="4" />
          <circle cx="13" cy="-13" r="3.6" />
          <circle cx="13" cy="0" r="3.6" />
          <circle cx="13" cy="13" r="3.6" />
          <path d="M-10 0 L9 -12 M-10 0 L9 0 M-10 0 L9 12" fill="none" />
        </template>
        <!-- app server -->
        <template v-else-if="kind === 'app'">
          <rect x="-16" y="-18" width="32" height="14" rx="3" />
          <rect x="-16" y="4" width="32" height="14" rx="3" />
          <circle cx="-9" cy="-11" r="1.6" fill-opacity="1" stroke="none" />
          <circle cx="-9" cy="11" r="1.6" fill-opacity="1" stroke="none" />
          <path d="M-2 -11 H10 M-2 11 H10" fill="none" />
        </template>
        <!-- database -->
        <template v-else-if="kind === 'db'">
          <ellipse cx="0" cy="-12" rx="15" ry="6" />
          <path d="M-15 -12 V12 a15 6 0 0 0 30 0 V-12" />
          <path d="M-15 0 a15 6 0 0 0 30 0" fill="none" />
        </template>
        <!-- cache -->
        <template v-else-if="kind === 'cache'">
          <path d="M5 -19 L-11 3 H-1 L-5 19 L11 -3 H1 Z" />
        </template>
        <!-- queue -->
        <template v-else-if="kind === 'queue'">
          <rect x="-19" y="-9" width="10" height="18" rx="2" />
          <rect x="-5" y="-9" width="10" height="18" rx="2" />
          <rect x="9" y="-9" width="10" height="18" rx="2" />
        </template>
        <!-- worker -->
        <template v-else-if="kind === 'worker'">
          <circle cx="0" cy="0" r="12" stroke-width="6" stroke-dasharray="5.4 5.4" fill="none" />
          <circle cx="0" cy="0" r="9" />
          <circle cx="0" cy="0" r="3" fill-opacity="1" stroke="none" />
        </template>
        <!-- object storage -->
        <template v-else-if="kind === 'storage'">
          <path d="M-15 -10 L-10 17 H10 L15 -10" />
          <ellipse cx="0" cy="-10" rx="15" ry="5" />
        </template>
      </g>
    </g>
    <template v-if="labelPos !== 'none'">
      <text
        v-if="label" class="sc-label" :y="labelY" text-anchor="middle"
        :style="{ fontSize: labelSize + 'px' }" font-weight="600" fill="#eaf0f8"
      >{{ label }}</text>
      <text
        v-if="sub" class="sc-sub" :y="labelY + labelSize + 3" text-anchor="middle"
        :style="{ fontSize: (labelSize - 3) + 'px' }" fill="#93a6bd"
      >{{ sub }}</text>
    </template>
  </g>
</template>

<style>
.sc-glyph.sc-hot rect:first-child {
  animation: sc-pulse 1.6s ease-in-out infinite;
}
@keyframes sc-pulse {
  0%, 100% { fill-opacity: 0.13; }
  50% { fill-opacity: 0.4; }
}
</style>
