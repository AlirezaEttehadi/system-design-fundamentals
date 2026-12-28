<script setup>
import { computed } from 'vue'

const props = defineProps({ step: Number, overview: Boolean })
const descriptions = [
  'DNS resolves the domain name to a network address.',
  'The load balancer routes each request to an app server.',
  'The database holds metadata. Object storage holds the photos.',
  'The cache speeds up repeated reads.',
  'The CDN serves photos and static content closer to users.',
  'Workers take slow jobs off the request path.',
  'The requirements determine which components belong here.',
]
const show = n => props.overview || props.step >= n
const focus = (...steps) => !props.overview && steps.includes(props.step)
const multiple = computed(() => !props.overview)
</script>

<template>
  <div class="stage stack" style="gap: 8px">
    <svg viewBox="0 0 880 280" width="880" role="img" aria-label="Example photo app architecture">
      <g class="camera" :class="{ lookup: focus(0), routing: focus(1) }">
        <g v-if="multiple" class="focusable" :class="{ quiet: step > 0 && step < 6 }">
          <rect x="14" y="12" width="78" height="44" rx="12" stroke="#7dd3fc" fill="#162e42" stroke-width="2" />
          <text x="53" y="41" fill="#7dd3fc">DNS</text>
          <ScArrow :points="[[53,92],[53,60]]" :flow="focus(0)" color="#7dd3fc" />
        </g>
        <ScGlyph kind="user" :x="53" :y="127" :label-size="19" label="Client" />
        <g v-if="show(1)" class="arrive">
          <ScArrow :points="[[87,127],[190,127]]" color="#7dd3fc" :flow="focus(1) || (overview && step >= 2)" />
          <ScGlyph kind="lb" :x="225" :y="127" :label-size="19" label="Load balancer" />
          <template v-if="multiple">
            <ScArrow v-for="y in [91,163]" :key="y" :points="[[259,127],[361,y]]" color="#5eead4" :flow="focus(1)" />
            <ScGlyph kind="app" :x="396" :y="91" label="App servers" label-pos="above" :label-size="19" />
            <ScGlyph kind="app" :x="396" :y="163" />
          </template>
          <template v-else>
            <ScArrow :points="[[259,127],[361,127]]" color="#5eead4" :flow="step >= 2" />
            <ScGlyph kind="app" :x="396" :y="127" label="App server" :label-size="19" />
          </template>
        </g>
        <g v-if="show(2)" class="arrive">
          <ScArrow :points="[[431,multiple ? 91 : 127],[567,multiple ? 116 : 127]]" :both="overview" :flow="focus(2) || (overview && step === 3)" color="#f4c14a" />
          <ScArrow v-if="multiple" :points="[[431,156],[567,139]]" :flow="focus(2) || (overview && step === 3)" color="#f4c14a" />
          <ScArrow :points="[[431,multiple ? 181 : 143],[567,211]]" :flow="focus(2) || (overview && step === 3)" color="#fb923c" />
          <ScGlyph kind="db" :x="600" :y="127" label="Database" :label-size="19" :scale=".9" />
          <ScGlyph kind="storage" :x="600" :y="226" label="Object storage" :label-size="19" :scale=".9" />
        </g>
        <g v-if="show(3)" class="arrive">
          <ScArrow :points="[[431,multiple ? 82 : 111],[567,29]]" color="#fb7185" :flow="focus(3)" />
          <ScGlyph kind="cache" :x="600" :y="29" :scale=".9" label="Cache" :label-size="19" />
        </g>
        <g v-if="multiple && show(4)" class="arrive">
          <rect x="185" y="204" width="80" height="44" rx="12" stroke="#5eead4" fill="#102f39" stroke-width="2" />
          <text x="225" y="233" fill="#5eead4">CDN</text>
          <ScArrow :points="[[53,188],[53,226],[178,226]]" color="#5eead4" :flow="focus(4)" />
          <ScArrow :points="[[272,226],[567,226]]" dashed color="#5eead4" />
        </g>
        <g v-if="multiple && show(5)" class="arrive">
          <ScArrow :points="[[431,171],[487,185],[753,185]]" color="#d8b4fe" :flow="focus(5)" />
          <ScGlyph kind="queue" :x="788" :y="185" label="Message queue" :label-size="19" />
          <ScArrow :points="[[788,150],[788,101]]" color="#34d399" :flow="focus(5)" />
          <ScGlyph kind="worker" :x="788" :y="66" label="Workers" label-pos="above" :label-size="19" />
        </g>
        <g v-if="overview">
          <text x="138" y="108" fill="#7dd3fc">Request</text>
          <text x="310" y="108" fill="#5eead4">Route</text>
          <g v-for="(label,i) in ['Choose parts','Assign roles','Connect them','Trace data']" :key="label">
            <text x="842" :y="74 + i*43" text-anchor="end" :fill="step === i || step === 4 ? '#5eead4' : '#9aafc9'">{{ label }}</text>
          </g>
        </g>
      </g>
    </svg>
    <div v-if="overview" :key="step" class="arrive accent">
      {{ ['Which components do we need?', 'What does each one do?', 'How do they communicate?', 'Where does the data go?', 'Together, do they meet the requirements?'][step] }}
    </div>
    <div v-else :key="step" class="arrive">{{ descriptions[step] }}</div>
  </div>
</template>

<style scoped>
svg { flex: none; font-weight: 600; font-size: 19px; text-anchor: middle }
.camera { transition: transform .42s ease-in-out }
.lookup { transform: translate(327px, 13px) scale(1.37) }
.routing { transform: translate(145px, 15px) scale(1.27) }
</style>
