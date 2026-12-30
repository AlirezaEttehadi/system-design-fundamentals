<script setup>
import { computed } from 'vue'

const props = defineProps({ step: Number })
const caching = computed(() => props.step < 2)
const stale = computed(() => props.step === 1)
const failure = computed(() => props.step >= 3)
const showCost = computed(() => props.step === 1 || props.step === 4)
</script>

<template>
  <div v-if="step < 5" :key="caching" class="stage example tradeoffs">
    <strong class="decision">{{ caching ? 'Cache' : 'Database Replication' }}</strong>

    <div v-if="caching" class="pair">
      <div class="copy">
        <svg width="76" height="76" aria-hidden="true">
          <ScGlyph kind="db" :x="38" :y="38" :scale="1.2" />
        </svg>
        <div>Database
          <b :key="stale" :class="{ change: stale }">{{ stale ? 'Updated post' : 'Original post' }}</b>
        </div>
      </div>
      <span class="relation" aria-hidden="true">{{ stale ? '≠' : '=' }}</span>
      <div class="copy">
        <svg width="76" height="76" aria-hidden="true">
          <ScGlyph kind="cache" :x="38" :y="38" :scale="1.2" />
        </svg>
        <div>Cache
          <b :class="{ stale }">Original post</b>
        </div>
      </div>
    </div>

    <div v-else class="pair">
      <div v-for="copy in [1, 2]" :key="copy" class="copy">
        <svg width="76" height="76" aria-hidden="true">
          <ScGlyph kind="db" :x="38" :y="38" :scale="1.2"
            :state="copy === 1 && failure ? 'hot' : 'normal'" />
        </svg>
        <div>Copy {{ copy }}
          <b v-if="copy === 1 && failure" class="offline change">Offline</b>
          <b v-else class="online">Online</b>
        </div>
      </div>
    </div>

    <div class="effects" :class="{ split: showCost }">
      <div class="gain detail">
        <div class="caption">What we gain</div>
        <strong v-if="step !== 3" class="performance">Performance</strong>
        <strong v-if="failure" class="availability">Availability</strong>
        <div v-if="caching">Faster reads, less database work</div>
        <div v-else-if="!failure">Reads can be faster.</div>
        <div v-else-if="step === 3">The other copy can keep the app online.</div>
        <div v-else>Reads can be faster and<br>the app can stay online.</div>
      </div>
      <div v-if="showCost" class="cost detail">
        <template v-if="caching">
          <div class="caption">What we risk</div>
          <strong class="consistency">Consistency</strong>
          <div>The feed may show stale data.</div>
        </template>
        <template v-else>
          <div class="caption">What it costs</div>
          <strong class="expense">Cost</strong><strong class="maintenance">Maintainability</strong>
          <div>Extra copies cost more and<br>take more work to manage.</div>
        </template>
      </div>
    </div>
  </div>

  <div v-else class="stage tradeoffs summary">
    <table aria-label="Trade-offs in the photo app">
      <thead>
        <tr><th>Decision</th><th>Potential gain</th><th>Trade-off</th></tr>
      </thead>
      <tbody>
        <tr>
          <th scope="row">Cache</th>
          <td class="performance">Performance</td>
          <td class="consistency">Consistency</td>
        </tr>
        <tr>
          <th scope="row">Replication</th>
          <td><span class="performance">Performance</span> · <span class="availability">Availability</span></td>
          <td><span class="expense">Cost</span> · <span class="maintenance">Maintainability</span></td>
        </tr>
      </tbody>
    </table>
    <strong class="takeaway accent">Your requirements determine which trade-offs make sense.</strong>
  </div>
</template>

<style scoped>
.stage.tradeoffs {
  display: grid;
  grid-template-columns: 1fr;
  gap: 0;
  line-height: 1.22;
  animation: reveal .25s ease-out;
}
.example { grid-template-rows: 54px 120px 1fr; text-align: center }
.decision { font-size: 32px }
.pair {
  position: relative;
  display: flex;
  justify-content: center;
  gap: 114px;
  padding-bottom: 14px;
}
.copy { display: flex; align-items: center; gap: 16px; width: 254px; text-align: left; color: #b6c7dc; font-size: 22px }
.copy b { display: block; color: var(--sc-ink); font-size: 26px; transition: color .3s ease }
.copy .online { color: var(--sc-good) }
.copy .offline { color: var(--sc-bad) }
.copy .stale { color: var(--sc-cache) }
.copy .change { animation: update .45s ease-out }
.copy :deep(.sc-hot rect:first-child) { animation-iteration-count: 1 }
.relation { position: absolute; top: 38px; transform: translateY(-50%); font-size: 40px; color: #b6c7dc }
.effects {
  display: grid;
  grid-template-columns: 1fr 1fr;
  border-top: 1px solid #35506b;
  align-self: stretch;
  padding-top: 18px;
}
.detail { font-size: 24px }
.detail strong { display: inline-block; font-size: 27px; margin: 6px 0 }
.detail strong + strong::before { content: '·'; margin: 0 9px; color: #b6c7dc }
.gain { transform: translateX(50%); transition: transform .3s ease, opacity .3s ease }
.split .gain { transform: translateX(0); opacity: .8 }
.cost { border-left: 1px solid #35506b; animation: reveal .25s ease-out .3s backwards }
.performance { color: var(--sc-db) }
.consistency { color: var(--sc-app) }
.availability { color: var(--sc-lb) }
.expense { color: var(--sc-storage) }
.maintenance { color: var(--sc-queue) }
.summary { grid-template-rows: 232px 1fr }
.summary table { width: 100%; text-align: left; font-size: 24px; border-collapse: collapse }
.summary tr { background: transparent; border: 0 }
.summary th, .summary td { padding: 18px 8px; border: 0; white-space: nowrap }
.summary thead th { font-size: 22px; color: #b6c7dc }
.summary tbody tr { border-top: 1px solid #35506b }
.summary td { font-weight: 600 }
.takeaway { text-align: center; font-size: 26px }
@keyframes update {
  from { opacity: .2; transform: translateY(-5px) }
  to { opacity: 1; transform: translateY(0) }
}
@keyframes reveal {
  from { opacity: 0 }
  to { opacity: 1 }
}
</style>
