<script setup>
import { computed } from 'vue'
import Heart from '~icons/ph/heart'
import Liked from '~icons/ph/heart-fill'
import PhotoPost from './PhotoPost.vue'

const props = defineProps({ step: Number })

const decisions = [
  {
    name: 'Caching', color: 'var(--sc-cache)',
    question: 'Should we cache the like count?',
    gain: 'A cache can speed up reads.',
    cost: 'The count may briefly be out of date.',
    recap: ['Faster reads', 'A count that can lag'],
  },
  {
    name: 'Async Processing', color: 'var(--sc-queue)',
    question: 'Update now or use a queue?',
    gain: 'A queue can let us respond sooner.',
    cost: 'The team has more components to run and monitor.',
    recap: ['Earlier response', 'More to monitor'],
  },
  {
    name: 'Scaling', color: 'var(--sc-app)',
    question: 'Should we add more servers?',
    gain: 'If the app servers are overloaded, adding capacity can help.',
    cost: 'Extra servers raise infrastructure costs.',
    recap: ['More capacity', 'Higher costs'],
  },
]

const current = computed(() => decisions[Math.max(0, props.step - 1)])
</script>

<template>
  <div class="stage likes">
    <div class="topics">
      <div v-for="decision in decisions" :key="decision.name" class="topic focusable"
        :style="{ '--tone': decision.color }"
        :class="{ quiet: current && decision !== current }"
        :aria-current="decision === current ? 'step' : undefined">
        {{ decision.name }}
      </div>
    </div>

    <div v-if="current" class="example">
      <div :key="step" class="visual">
        <template v-if="step === 0">
          <div class="photo"><PhotoPost style="width: 230px" /></div>
          <div class="likes-count"><Heart />120 likes</div>
          <span class="caption">Example post</span>
        </template>

        <template v-else-if="step === 1">
          <div class="caption">Example like counts</div>
          <div class="counts">
            <div v-for="kind in ['db', 'cache']" :key="kind">
              <svg width="66" height="66" aria-hidden="true">
                <ScGlyph :kind="kind" :x="33" :y="33" />
              </svg>
              <span>{{ kind === 'db' ? 'Database' : 'Cache' }}</span>
              <strong :class="kind">{{ kind === 'db' ? '121' : '120' }}</strong>
            </div>
          </div>
        </template>

        <template v-else-if="step === 2">
          <div class="tap">
            <span class="heart" aria-hidden="true"><Heart /><Liked class="fill" /></span>
            Like
          </div>
          <svg width="310" viewBox="0 0 310 160" role="img" aria-label="The app queues the update for a worker">
            <ScGlyph kind="app" :x="49" :y="69" label="App" :label-size="20" />
            <ScArrow :points="[[82,69],[122,69]]" color="#d8b4fe" flow />
            <ScGlyph kind="queue" :x="155" :y="69" label="Queue" :label-size="20" />
            <ScArrow :points="[[188,69],[228,69]]" color="#34d399" flow />
            <ScGlyph kind="worker" :x="261" :y="69" label="Worker" :label-size="20" />
          </svg>
        </template>

        <template v-else>
          <div class="caption">The photo goes viral</div>
          <svg width="310" viewBox="0 0 310 196" role="img" aria-label="A spike in requests spreads across additional app servers">
            <text x="64" y="188">Requests</text>
            <text x="238" y="188">App servers</text>
            <g v-for="(y,i) in [84,29,139]" :key="y" :class="{ added: i > 0 }">
              <ScGlyph kind="app" :x="238" :y="y" :scale=".78" />
              <ScArrow v-for="offset in [-11,0,11]" :key="offset"
                :points="[[30,y+offset],[209,y+offset]]" color="#7dd3fc" flow :width="2" :head="8" />
            </g>
          </svg>
        </template>
      </div>

      <div class="explanation">
        <strong class="question">{{ current.question }}</strong>
        <div v-if="step === 0" class="assumption">In this app, people read the count far more often than they change it.</div>
        <div v-else :key="step" class="trade">
          <div class="accent">{{ current.gain }}</div>
          <div class="rule"></div>
          <div>{{ current.cost }}</div>
        </div>
      </div>
    </div>

    <div v-else class="summary">
      <div class="recap">
        <div v-for="decision in decisions" :key="decision.name">
          <strong class="accent">{{ decision.recap[0] }}</strong>
          <div>{{ decision.recap[1] }}</div>
        </div>
      </div>
      <strong class="takeaway highlight">Even a Like button involves system design.</strong>
    </div>
  </div>
</template>

<style scoped>
.stage.likes {
  display: grid;
  grid-template-rows: 58px 1fr;
  grid-template-columns: 1fr;
  align-items: stretch;
  gap: 12px;
}
.topics, .recap { display: grid; grid-template-columns: repeat(3, 1fr); align-items: center; text-align: center }
.topics { border-bottom: 1px solid #35506b }
.topic { position: relative; justify-self: center; font-weight: 600; color: var(--tone); font-size: 24px }
.topic.quiet { opacity: .8 }
.topic[aria-current] { transform: scale(1.08) }
.topic[aria-current]::after {
  content: '';
  position: absolute;
  height: 3px;
  inset: auto 0 -13px;
  background: currentColor;
}
.example { display: grid; grid-template-columns: 310px 1fr; gap: 40px; align-items: center }
.visual { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px }
.photo { height: 148px; overflow: hidden; border-radius: 12px }
.photo > div { transform: translateY(-30px) }
.likes-count, .tap { display: flex; gap: 12px; align-items: center; font-size: 29px; font-weight: 600 }
.likes-count svg, .tap svg { font-size: 42px; color: var(--sc-cache) }
.heart { display: grid; animation: tap .5s ease-out .24s }
.heart svg { grid-area: 1 / 1; font-size: 58px }
.heart .fill { animation: reveal .18s ease-out .35s backwards }
.counts { display: flex; gap: 40px; margin-top: 12px }
.counts > div { display: grid; justify-items: center; gap: 6px; font-size: 22px }
.counts strong { font-size: 38px }
.db { color: var(--sc-db); animation: tap .5s ease-out }
.cache { color: var(--sc-cache) }
.visual text { fill: var(--sc-ink); text-anchor: middle; font-size: 20px; font-weight: 600 }
.added { animation: reveal .4s ease-out .65s backwards }
.explanation { display: grid; grid-template-rows: 54px 162px; gap: 10px; align-items: center }
.question { font-size: 32px; line-height: 1.15; letter-spacing: -.025em }
.assumption { align-self: start; margin-top: 10px }
.trade { display: grid; grid-template-rows: 72px 1px 72px; align-items: center; gap: 8px }
.summary { display: grid; grid-template-rows: 166px 1fr; align-items: center; text-align: center }
.recap > div + div { border-left: 1px solid #35506b }
.recap strong { display: block; margin-bottom: 14px }
.takeaway { font-size: 30px }
.visual, .trade, .summary { animation: reveal .26s ease-out }
@keyframes reveal {
  from { opacity: 0 }
  to { opacity: 1 }
}
@keyframes tap {
  0% { transform: scale(.8) }
  45% { transform: scale(1.15) }
  100% { transform: scale(1) }
}
</style>
