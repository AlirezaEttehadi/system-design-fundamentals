<script setup>
// Server or key marker on a ScRing.
//  kind="server": filled disc with the server name inside and the ring position outside.
//  kind="key":    small diamond with its position as the label.
// `rOff` moves the marker off the ring track (a thin tether line is drawn back to the track).
import { computed, inject } from 'vue'
import { pointOn, angleOf } from './ringMath.js'

const props = defineProps({
  pos: { type: Number, required: true },
  label: String, // server name (inside the disc) or key label
  sub: String, // outside caption for servers (usually the position)
  kind: { type: String, default: 'server' }, // server | key
  color: { type: String, default: '#eaf0f8' },
  size: Number, // server disc radius / key half-size
  rOff: { type: Number, default: 0 },
  labelDist: { type: Number, default: 0 }, // extra distance of the outside caption
  inside: Boolean, // put caption on the inner side of the marker
  state: { type: String, default: 'normal' }, // normal | dim | new | gone
  textSize: { type: Number, default: 12 },
})

const ring = inject('scRing')

const g = computed(() => {
  const radius = ring.r + props.rOff
  const [x, y] = pointOn(ring, props.pos, radius)
  const [tx, ty] = pointOn(ring, props.pos, ring.r)
  const a = angleOf(props.pos, ring.max)
  const dirx = Math.sin(a)
  const diry = -Math.cos(a)
  const sz = props.size ?? (props.kind === 'server' ? 15 : 7)
  const sign = props.inside ? -1 : 1
  const dist = sz + 13 + props.labelDist
  const lx = x + sign * dirx * dist
  const ly = y + sign * diry * dist
  const dx = sign * dirx
  const anchor = dx > 0.35 ? 'start' : dx < -0.35 ? 'end' : 'middle'
  // nudge text sideways so it clears the marker when anchored start/end
  const nudge = anchor === 'start' ? -6 : anchor === 'end' ? 6 : 0
  return { x, y, tx, ty, sz, lx: lx + nudge, ly, anchor }
})

const caption = computed(() => (props.kind === 'server' ? props.sub : props.label))
const opacity = computed(() => (props.state === 'dim' ? 0.4 : 1))
</script>

<template>
  <g class="sc-ring-node" :opacity="opacity">
    <line
      v-if="rOff !== 0" :x1="g.tx" :y1="g.ty" :x2="g.x" :y2="g.y"
      :stroke="color" stroke-width="1.4" stroke-dasharray="3 3" opacity="0.7"
    />
    <template v-if="kind === 'server'">
      <circle
        :cx="g.x" :cy="g.y" :r="g.sz" :fill="state === 'gone' ? 'rgba(248,113,113,0.12)' : '#0a141f'"
        :stroke="state === 'gone' ? '#f87171' : color" :stroke-width="state === 'new' ? 3.2 : 2.4"
        :stroke-dasharray="state === 'gone' ? '4 3' : undefined"
      />
      <circle :cx="g.x" :cy="g.y" :r="g.sz - 2" :fill="state === 'gone' ? '#f87171' : color" fill-opacity="0.2" />
      <text
        :x="g.x" :y="g.y + textSize * 0.36" text-anchor="middle" :style="{ fontSize: (textSize) + 'px' }"
        font-weight="800" :fill="state === 'gone' ? '#fecaca' : color"
      >{{ label }}</text>
    </template>
    <template v-else>
      <rect
        :x="g.x - g.sz" :y="g.y - g.sz" :width="g.sz * 2" :height="g.sz * 2" rx="1.5"
        :fill="color" stroke="#0a141f" stroke-width="1.6"
        :transform="`rotate(45 ${g.x} ${g.y})`"
      />
    </template>
    <text
      v-if="caption" :x="g.lx" :y="g.ly + textSize * 0.36" :text-anchor="g.anchor"
      :style="{ fontSize: (kind === 'server' ? textSize : textSize - 0.5) + 'px' }" :font-weight="kind === 'server' ? 600 : 700"
      :fill="kind === 'server' ? '#93a6bd' : color"
    >{{ caption }}</text>
  </g>
</template>
