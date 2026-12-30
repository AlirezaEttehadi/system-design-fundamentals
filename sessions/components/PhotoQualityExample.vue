<script setup>
import Arrow from '~icons/ph/arrow-right'
import Users from '~icons/ph/users'
import Crowd from '~icons/ph/users-three'
import Person from '~icons/ph/user'
import Timer from '~icons/ph/timer'
import Throughput from '~icons/ph/speedometer'
import Bug from '~icons/ph/bug'
import Code from '~icons/ph/code'
import Coins from '~icons/ph/coins'

defineProps({ quality: String })
</script>

<template>
  <div class="illustration">
    <template v-if="quality === 'Scalability'">
      <div class="item"><Users />Thousands</div>
      <Arrow class="arrow" />
      <div class="item"><Crowd />10 million</div>
    </template>

    <svg v-else-if="quality === 'Availability'" viewBox="0 0 228 100" width="228" role="img"
      aria-label="One app server is down. The other is running.">
      <ScGlyph kind="app" :x="58" :y="35" state="hot" />
      <ScGlyph kind="app" :x="170" :y="35" />
      <text x="58" y="91" fill="var(--sc-bad)">Offline</text>
      <text x="170" y="91" fill="var(--sc-lb)">Online</text>
    </svg>

    <template v-else-if="quality === 'Reliability'">
      <div class="item">
        <PhotoPost class="thumbnail" />
        <span class="correct">Once</span>
      </div>
      <div class="item">
        <div class="copies"><PhotoPost class="thumbnail" /><PhotoPost class="thumbnail" /></div>
        <span class="error">Twice</span>
      </div>
    </template>

    <div v-else-if="quality === 'Performance'" class="metrics">
      <div><Timer />Target &lt; 200 ms</div>
      <div><Throughput />Work per second</div>
    </div>

    <template v-else-if="quality === 'Consistency'">
      <div v-for="viewer in ['User A', 'User B']" :key="viewer" class="item">
        <PhotoPost class="thumbnail" />
        <span class="viewer"><Person />{{ viewer }}</span>
      </div>
    </template>

    <template v-else-if="quality === 'Maintainability'">
      <div class="item"><Bug class="error" />Find a bug</div>
      <Arrow class="arrow" />
      <div class="item"><Code />Fix the bug</div>
    </template>

    <template v-else-if="quality === 'Cost'">
      <div class="item">
        <svg class="resources" width="112" viewBox="0 0 112 50" aria-hidden="true">
          <ScGlyph kind="app" :x="27" :y="25" :scale=".82" />
          <ScGlyph kind="storage" :x="85" :y="25" :scale=".82" />
        </svg>
        Resources
      </div>
      <Arrow class="arrow" />
      <div class="item"><Coins />Cost</div>
    </template>

    <PhotoPost v-else style="width: 90px" />
  </div>
</template>

<style scoped>
.illustration {
  display: flex;
  align-items: center;
  justify-content: space-evenly;
  height: 100px;
  color: var(--sc-ink);
  text-anchor: middle;
  font-size: 19px;
  font-weight: 600;
  line-height: 1.15;
  animation: appear .28s ease-out;
}
@keyframes appear {
  from { opacity: 0; transform: scale(.94) }
  to { opacity: 1; transform: scale(1) }
}
.item { display: grid; justify-items: center; gap: 7px }
.item > svg:not(.resources) { font-size: 50px; color: var(--tone) }
.arrow { font-size: 30px; color: #b6c7dc }
.thumbnail { width: 58px }
.copies, .viewer, .metrics > div { display: flex; align-items: center; gap: 5px }
.correct { color: var(--sc-worker) }
.illustration .item .error { color: var(--sc-bad) }
.viewer svg { color: var(--tone); font-size: 22px }
.metrics { display: grid; gap: 10px; font-size: 21px }
.metrics > div { gap: 12px }
.metrics svg { color: var(--tone); font-size: 34px }
</style>
