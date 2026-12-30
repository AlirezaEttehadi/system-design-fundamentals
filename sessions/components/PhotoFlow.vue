<script setup>
import { computed } from 'vue'

const props = defineProps({
  points: Array,
  color: String,
  phase: Number,
  hops: Number,
  reverse: Boolean,
})

// The arrowhead and the moving dot follow the same route, even on the way back.
const path = computed(() => props.reverse && props.phase >= 0 ? [...props.points].reverse() : props.points)
const packet = computed(() => ({
  offsetPath: "path('M" + path.value.map(p => p.join(' ')).join(' L') + "')",
  animationDelay: (props.phase * .85 + .25) + 's',
}))
</script>

<template>
  <g class="route" :class="{ idle: phase < 0 }">
    <ScArrow :points="path" :color="color" :width="phase < 0 ? 2.4 : 3.5" />
    <circle v-if="phase >= 0" class="packet" :class="'hops-' + hops"
      :style="packet" :fill="color" r="5.5" />
  </g>
</template>

<style scoped>
.route { transition: opacity .25s ease }
.route.idle { opacity: .24 }
.packet { opacity: 0; stroke: white; stroke-width: 1.5; animation: one 1.7s linear infinite }
.hops-2 { animation: two 1.7s linear infinite }
.hops-3 { animation: three 2.55s linear infinite }
@keyframes one {
  0% { opacity: 0; offset-distance: 0% }
  5%, 85% { opacity: 1 }
  90%, 100% { opacity: 0; offset-distance: 100% }
}
@keyframes two {
  0% { opacity: 0; offset-distance: 0% }
  4%, 46% { opacity: 1 }
  50%, 100% { opacity: 0; offset-distance: 100% }
}
@keyframes three {
  0% { opacity: 0; offset-distance: 0% }
  3%, 30% { opacity: 1 }
  33.333%, 100% { opacity: 0; offset-distance: 100% }
}
</style>
