<script setup>
// Base hash-ring track. Place inside an <svg>; (cx, cy) is the ring centre.
// Children (ScRingArc, ScRingNode) go in the default slot and inherit the geometry.
// Positions run clockwise from the top, so 0 sits at 12 o'clock.
import { computed, provide } from 'vue'
import { pointOn } from './ringMath.js'

const props = defineProps({
  cx: { type: Number, default: 0 },
  cy: { type: Number, default: 0 },
  r: { type: Number, default: 110 },
  max: { type: Number, default: 1000 }, // ring size: positions 0 .. max-1
  ticks: { type: Array, default: () => [0] },
  tickSize: { type: Number, default: 11 },
  center: String,
  centerSub: String,
  centerSize: { type: Number, default: 15 },
})

provide('scRing', props)

const tickMarks = computed(() =>
  props.ticks.map((t) => {
    const [x1, y1] = pointOn(props, t, props.r - 5)
    const [x2, y2] = pointOn(props, t, props.r + 5)
    const [lx, ly] = pointOn(props, t, props.r - 20)
    return { t, x1, y1, x2, y2, lx, ly }
  }),
)
</script>

<template>
  <g class="sc-ring">
    <circle :cx="cx" :cy="cy" :r="r" fill="rgba(16,27,43,0.55)" stroke="#2a3f5c" stroke-width="3" />
    <g v-for="m in tickMarks" :key="m.t">
      <line :x1="m.x1" :y1="m.y1" :x2="m.x2" :y2="m.y2" stroke="#6d829b" stroke-width="1.6" />
      <text
        :x="m.lx" :y="m.ly + tickSize * 0.35" text-anchor="middle"
        :style="{ fontSize: (tickSize) + 'px' }" fill="#6d829b" font-weight="600"
      >{{ m.t }}</text>
    </g>
    <text
      v-if="center" :x="cx" :y="cy - (centerSub ? 2 : -centerSize * 0.35)" text-anchor="middle"
      :style="{ fontSize: (centerSize) + 'px' }" fill="#93a6bd" font-weight="700"
    >{{ center }}</text>
    <text
      v-if="centerSub" :x="cx" :y="cy + centerSize + 2" text-anchor="middle"
      :style="{ fontSize: (centerSize - 3) + 'px' }" fill="#6d829b"
    >{{ centerSub }}</text>
    <slot />
  </g>
</template>
