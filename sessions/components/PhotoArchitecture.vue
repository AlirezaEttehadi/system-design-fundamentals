<script setup>
import { computed } from 'vue'

const props = defineProps({ step: Number, flow: Boolean, overviewCaption: String })

const structure = [
  'The app server runs the code. The database stores photo details.',
  'A load balancer spreads traffic across app servers.',
  'Object storage gives us room for a growing photo collection.',
  'A cache can save repeated trips to the database.',
  'A CDN (Content Delivery Network) serves photos closer to users.',
  'Workers handle queued jobs so users don’t have to wait.',
  'Every component should have a reason to exist.',
]

const nodes = [
  { id: 'user', label: 'Client', x: 60, y: 115, above: true, from: 0 },
  { id: 'lb', label: 'Load balancer', x: 219, y: 115, above: true, from: 1 },
  { id: 'db', label: 'Database', x: 600, y: 115, from: 0 },
  { id: 'storage', label: 'Object storage', x: 600, y: 221, from: 2 },
  { id: 'cache', label: 'Cache', x: 600, y: 32, from: 3 },
  { id: 'cdn', label: 'CDN', x: 219, y: 202, from: 4 },
  { id: 'queue', label: 'Message queue', x: 789, y: 182, from: 5 },
  { id: 'worker', label: 'Workers', x: 789, y: 62, above: true, from: 5 },
]

const links = {
  request: { from: 1, color: '#7dd3fc', points: [[94,115],[185,115]] },
  first:   { from: 1, color: '#5eead4', points: [[253,115],[357,78]] },
  second:  { from: 1, color: '#5eead4', points: [[253,115],[357,144]] },
  details: { from: 1, color: '#f4c14a', points: [[458,115],[566,115]] },
  upload:  { from: 2, color: '#fb923c', points: [[40,149],[40,249],[485,249],[566,226]] },
  lookup:  { from: 3, color: '#fb7185', points: [[458,61],[566,32]] },
  photo:   { from: 4, color: '#5eead4', points: [[169,210],[66,210],[66,149]] },
  getPhoto: { color: '#7dd3fc', points: [[85,149],[85,189],[169,189]] },
  job:     { from: 5, color: '#d8b4fe', points: [[458,151],[516,182],[755,182]] },
  work:    { from: 5, color: '#34d399', points: [[789,148],[789,96]] },
}

const flows = [
  { caption: 'What happens when you upload a photo and open your feed?' },
  { caption: 'The app saves photo metadata in the database.',
    nodes: ['user','lb','app','db'], path: ['request','first','details'] },
  { caption: 'Your phone uploads the file directly to object storage.',
    nodes: ['user','storage'], path: ['upload'] },
  { caption: 'A worker picks up a job to create thumbnails.',
    nodes: ['app','queue','worker'], path: ['job','work'] },
  { caption: 'The app checks the cache for the list of posts.',
    nodes: ['user','lb','app','cache'], path: ['request','first','lookup'] },
  { caption: 'Your phone receives the posts and image addresses.',
    nodes: ['cache','app','lb','user'], path: ['lookup','first','request'], reverse: true },
  { caption: 'Your phone downloads the photos from the CDN.',
    nodes: ['user','cdn'], path: ['getPhoto','photo'] },
  { caption: 'Photo files and post details travel separately.' },
]

const scene = computed(() => props.flow ? flows[props.step] : null)
const stage = computed(() => props.flow || props.overviewCaption ? structure.length - 1 : props.step)
const caption = computed(() => props.overviewCaption ?? scene.value?.caption ?? structure[props.step])
const overview = computed(() => stage.value === structure.length - 1 && !scene.value?.path)
const visibleNodes = computed(() => nodes.filter(n => n.from <= stage.value))
const visibleLinks = computed(() => Object.entries(links).filter(([id, link]) =>
  link.from != null ? link.from <= stage.value : scene.value?.path?.includes(id),
))

function emphasis(id, from) {
  const active = !overview.value && (props.flow ? scene.value.nodes.includes(id) : from === stage.value)
  return { active, quiet: !active && !overview.value }
}
</script>

<template>
  <div class="stage stack architecture">
    <svg viewBox="0 0 880 282" width="880" role="img" :aria-label="caption">
      <g class="camera" :class="{ core: stage < 5, simple: stage === 0 }">
        <g v-if="stage" class="unit focusable" :class="emphasis('app', 1)">
          <rect x="325" y="12" width="133" height="172" rx="16" stroke="#818dcb" fill="#16233b" />
          <text x="391" y="40" fill="#c7d2fe">App servers</text>
          <ScGlyph kind="app" :x="391" :y="78" :scale=".9" />
          <ScGlyph kind="app" :x="391" :y="144" :scale=".9"
            :state="scene?.path?.includes('first') ? 'dim' : 'normal'" />
        </g>
        <g v-else>
          <ScGlyph kind="app" :x="391" :y="115" label="App server" label-pos="above" :label-size="20" />
          <ScArrow :points="[[94,115],[357,115]]" color="#7dd3fc" />
          <ScArrow :points="[[425,115],[566,115]]" color="#f4c14a" />
        </g>

        <g v-if="stage" :key="flow ? step : 'overview'">
          <template v-for="[id, link] in visibleLinks" :key="id">
            <PhotoFlow v-if="scene?.path" :points="link.points" :color="link.color"
              :phase="scene.path.indexOf(id)" :hops="scene.path.length" :reverse="scene.reverse" />
            <ScArrow v-else :points="link.points" :color="link.color" class="focusable"
              :class="{ quiet: !overview && stage !== link.from, jobs: !overviewCaption && link.from === 5 }" />
          </template>
        </g>

        <g v-for="node in visibleNodes" :key="node.id" class="unit focusable"
          :class="[emphasis(node.id, node.from), { jobs: !flow && !overviewCaption && node.from === 5 }]">
          <template v-if="node.id === 'cdn'">
            <rect x="177" y="176" width="84" height="52" rx="12" stroke="#5eead4" fill="#102f39" stroke-width="2" />
            <text x="219" y="209" fill="#5eead4">CDN</text>
          </template>
          <ScGlyph v-else :kind="node.id" :x="node.x" :y="node.y" :scale=".92"
            :label="node.label" :label-size="20" :label-pos="node.above ? 'above' : 'below'" />
        </g>
      </g>
    </svg>
    <div :key="step" :class="overview ? 'accent' : 'arrive'">
      <strong v-if="scene?.path" :class="step <= 3 ? 'highlight' : 'accent'">{{ step <= 3 ? 'Write path' : 'Read path' }}</strong>
      {{ caption }}
    </div>
  </div>
</template>

<style scoped>
.stage.architecture { gap: 8px; font-size: 24px }
svg { flex: none; font-weight: 600; font-size: 20px; text-anchor: middle }
.camera { transition: transform .42s ease-in-out }
.core { transform: translateX(86px) }
.simple { transform: translate(86px, 36px) }
/* Leave room for the right column before revealing its nodes and arrows. */
.jobs { animation: reveal-jobs .2s ease-out .42s backwards }
@keyframes reveal-jobs {
  from { opacity: 0; visibility: hidden }
  to { opacity: 1; visibility: visible }
}
.unit { transform-box: fill-box; transform-origin: center }
.unit.active { transform: scale(1.08) }
strong { margin-right: 14px }
</style>
