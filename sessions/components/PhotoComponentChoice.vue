<script setup>
import { computed } from 'vue'

const props = defineProps({ step: Number })
const tools = [
  ['lb', 'Load balancer'],
  ['cache', 'Cache'],
  ['db', 'Database'],
  ['storage', 'Object storage'],
  ['queue', 'Message queue'],
]
const questions = [
  ['How does it work?', 'It keeps copies of posts'],
  ['What does it solve?', 'Slow feed reads'],
  ['What’s the trade-off?', 'You might see an outdated post'],
]
const exploring = computed(() => props.step > 0 && props.step < 5)
</script>

<template>
  <div class="stage choice">
    <div class="tools">
      <div v-for="[kind, name] in tools" :key="kind" class="tool focusable"
        :class="{ quiet: exploring && kind !== 'cache', selected: exploring && kind === 'cache' }">
        <svg width="66" height="66" viewBox="0 0 66 66" aria-hidden="true">
          <ScGlyph :kind="kind" :x="33" :y="33" />
        </svg>
        {{ name }}
      </div>
    </div>
    <div v-if="!step" class="intro">
      <strong>Think of these components as a toolbox.</strong>
      <span>Which tools fit your requirements?</span>
    </div>
    <template v-else>
      <div v-if="exploring" class="goal arrive">Could a cache help the feed open in under 200 ms?</div>
      <strong v-else class="goal highlight arrive">Learn the building blocks, not entire architectures.</strong>
      <div class="questions">
        <div v-for="([question, answer], i) in questions" :key="question"
          class="question focusable" :class="{ quiet: exploring && step > i + 2, accent: step === i + 2 }">
          <template v-if="step >= i + 2">
            <b class="arrive">{{ question }}</b>
            <span v-if="exploring" class="arrive">{{ answer }}</span>
          </template>
        </div>
      </div>
    </template>
  </div>
</template>

<style scoped>
.video .stage.choice {
  display: grid;
  grid-template-rows: 107px 66px 1fr;
  grid-template-columns: 1fr;
  align-items: stretch;
  gap: 0;
}
.tools {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  justify-items: center;
  border-bottom: 1px solid #35506b;
}
.tool {
  display: grid;
  justify-items: center;
  align-content: start;
  font-weight: 600;
  font-size: 20px;
}
.selected {
  transform: scale(1.08);
  color: var(--sc-cache);
}
.selected svg { outline: 2px solid currentColor; border-radius: 15px }
.intro {
  grid-row: 2 / 4;
  display: grid;
  align-content: center;
  justify-items: center;
  gap: 14px;
  font-size: 27px;
}
.intro strong { font-size: 32px }
.goal { align-self: center; text-align: center; font-size: 27px; font-weight: 600 }
.goal:not(.highlight) { color: #7dd3fc }
.questions { display: grid; grid-template-columns: repeat(3, 1fr) }
.question {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding-top: 14px;
  gap: 11px;
  text-align: center;
  font-size: 24px;
}
.question b { font-weight: 600 }
.question span { max-width: 240px }
</style>
