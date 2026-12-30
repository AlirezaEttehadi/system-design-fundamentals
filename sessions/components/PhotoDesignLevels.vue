<script setup>
import { computed } from 'vue'

const props = defineProps({ step: Number })
const inside = computed(() => props.step >= 1 && props.step <= 3)
const rows = [
  ['Building blocks', 'Functions, classes and data structures', 'Servers, databases, caches, queues and storage'],
  ['Interactions', 'Function calls and return values', 'Network requests, messages and replication'],
  ['Key question', 'Is the algorithm correct and efficient?', 'Can the system handle load and failures?'],
]
</script>

<template>
  <div class="stage levels">
    <div v-if="step === 7" class="summary arrive">
      <table>
        <thead>
          <tr><th scope="col">Criterion</th><th scope="col" class="code">Writing code</th><th scope="col" class="highlight">Designing the system</th></tr>
        </thead>
        <tbody>
          <tr v-for="row in rows" :key="row[0]">
            <th scope="row">{{ row[0] }}</th>
            <td>{{ row[1] }}</td>
            <td>{{ row[2] }}</td>
          </tr>
        </tbody>
      </table>
      <strong>System design operates at a broader level. You still need good code.</strong>
    </div>
    <template v-else>
      <div v-if="!step" class="intro">
        <strong>One app server</strong>
        <div>What happens inside it?</div>
      </div>
      <div v-else class="criteria" :class="inside ? 'code' : 'highlight'">
        <strong>{{ inside ? 'Code level' : 'System level' }}</strong>
        <div v-for="(row, i) in rows" :key="row[0]" class="criterion focusable"
          :aria-current="step === i + (inside ? 1 : 4) ? 'step' : undefined">
          {{ row[0] }}
        </div>
      </div>
      <div class="viewport" :class="{ inside }">
        <svg class="map" :aria-hidden="inside" viewBox="0 0 584 250" role="img" aria-label="App servers in the photo-sharing system">
          <g :class="{ quiet: !step }">
            <ScGlyph kind="user" :x="36" :y="107" />
            <text x="36" y="61">Client</text>
            <ScGlyph kind="lb" :x="158" :y="107" />
            <text x="158" y="61">Load balancer</text>
            <ScArrow :points="[[69,107],[125,107]]" color="#7dd3fc" :flow="step === 5" />
            <ScArrow v-for="y in [74,140]" :key="y" :points="[[191,107],[264,y]]"
              color="#5eead4" :flow="step === 5 && y === 74" />
            <ScGlyph kind="app" :x="296" :y="140" />
            <ScArrow :points="[[328,61],[385,33]]" color="#fb7185" />
            <ScGlyph kind="cache" :x="416" :y="33" :scale=".85" />
            <ScArrow v-for="y in [74,140]" :key="y" :points="[[328,y],[385,y === 74 ? 111 : 132]]" color="#f4c14a" />
            <ScGlyph kind="db" :x="416" :y="121" :scale=".85" />
            <ScGlyph kind="storage" :x="416" :y="215" :scale=".85" />
            <g text-anchor="start">
              <text x="449" y="38">Cache</text>
              <text v-if="step < 5" x="449" y="126">Database</text>
              <text x="449" y="220">Object storage</text>
            </g>
            <ScArrow :points="step < 4 ? [[36,140],[36,215],[385,215]] : [[36,140],[36,243],[367,243],[389,224]]" color="#fb923c" />
            <g v-if="step >= 4">
              <ScArrow :points="[[296,172],[296,188]]" :head="7" color="#d8b4fe" :flow="step === 5" />
              <ScGlyph kind="queue" :x="296" :y="214" :scale=".76" />
              <text x="196" y="220">Message queue</text>
            </g>
            <g v-if="step >= 5">
              <text x="484" y="78" fill="#f4c14a">Database replicas</text>
              <ScArrow :points="[[447,121],[517,121]]" color="#f4c14a" :flow="step === 5" />
              <ScGlyph kind="db" :x="548" :y="121" :scale=".85" />
              <text x="484" y="167" fill="#f4c14a">Replication</text>
            </g>
          </g>
          <text x="296" y="29">App servers</text>
          <rect v-if="!step" x="263" y="41" width="66" height="66" rx="15" stroke="#a5b4fc" stroke-width="2" fill="none" />
          <ScGlyph kind="app" :x="296" :y="74" />
        </svg>
        <svg class="detail" :aria-hidden="!inside" viewBox="0 0 584 250" role="img" aria-label="Code running inside one app server">
          <rect x="2" y="2" width="580" height="246" rx="20" fill="#121f32" stroke="#a5b4fc" stroke-width="2" />
          <text x="292" y="41" fill="#a5b4fc" class="label">Inside one app server</text>
          <g v-for="x in [105,479]" :key="x">
            <rect :x="x-78" y="81" width="156" height="64" rx="12" fill="#16304a" stroke="#7dd3fc" />
            <text :x="x" y="121" class="label">Function</text>
          </g>
          <g v-if="step >= 2">
            <ScArrow :points="[[194,97],[390,97]]" label="Call" :label-size="19" color="#7dd3fc" :flow="step === 2" />
            <ScArrow :points="[[390,131],[194,131]]" label="Return value" :label-size="19" :ly="24" color="#5eead4" :flow="step === 2" />
          </g>
          <path d="M27 180H557" stroke="#35506b" />
          <text x="144" y="222" class="label">Classes</text>
          <text x="409" y="222" class="label">Data structures</text>
        </svg>
      </div>
      <div class="caption-line" :key="step">
        <span class="arrive">{{ step ? rows[(step - 1) % 3][inside ? 1 : 2] : 'The same photo app, seen at two levels' }}</span>
      </div>
    </template>
  </div>
</template>

<style scoped>
.stage.levels {
  display: grid;
  grid-template-columns: 272px 584px;
  grid-template-rows: 250px 1fr;
  gap: 8px 24px;
}
.intro strong, .criteria strong { font-size: 30px }
.intro strong { color: var(--sc-app) }
.intro div { margin-top: 12px }
.code { color: var(--sc-user) }
.criteria { display: grid; gap: 14px; text-align: center }
.criterion {
  background: #16293f;
  border: 2px solid transparent;
  padding: 8px;
  border-radius: 10px;
  color: #b6c7dc;
  font-size: 23px;
  font-weight: 600;
}
.criterion[aria-current] { color: inherit; border-color: currentColor; transform: scale(1.06) }
.viewport { position: relative; height: 250px; overflow: hidden }
svg {
  position: absolute;
  inset: 0;
  width: 100%;
  fill: var(--sc-ink);
  text-anchor: middle;
  font-size: 18px;
  font-weight: 600;
  transform-origin: 296px 74px;
  transition: transform .48s ease-in-out, opacity .28s ease;
}
.label { font-size: 24px }
.detail { transform: scale(.12); opacity: 0 }
.inside .map { transform: scale(5); opacity: 0 }
.inside .detail { transform: scale(1); opacity: 1 }
.caption-line {
  grid-column: 1 / -1;
  border-top: 1px solid #35506b;
  display: grid;
  align-self: stretch;
  place-items: center;
  font-size: 26px;
}
.summary { grid-area: 1 / 1 / -1 / -1; text-align: center }
.summary table { table-layout: fixed; margin: 0; width: 100%; font-size: 22px; line-height: 1.17; text-align: left }
.summary th, .summary td { padding: 9px 10px; border-bottom: 1px solid #35506b }
.summary tr { background: transparent }
.summary th:first-child { width: 21%; font-size: 21px }
.summary thead th { font-size: 25px }
.summary strong { display: block; margin-top: 16px; font-size: 24px }
</style>
