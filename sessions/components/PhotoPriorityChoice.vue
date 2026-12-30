<script setup>
import Timer from '~icons/ph/timer'
import Pulse from '~icons/ph/pulse'
import Shield from '~icons/ph/shield-check'
import PhotoPost from './PhotoPost.vue'

defineProps({ step: Number })
const options = [
  { name: 'Performance', icon: Timer, tone: 'var(--sc-db)', goal: 'Open the feed in under 200 ms' },
  { name: 'Availability', icon: Pulse, tone: 'var(--sc-lb)', goal: 'Keep the app running if a server fails' },
  { name: 'Durability', icon: Shield, tone: 'var(--sc-user)', goal: 'Prevent the loss of uploaded photos' },
]
</script>

<template>
  <div class="stage priorities">
    <div class="prompt">
      <h1>What would you prioritize first?</h1>
      <PhotoPost style="width: 104px" />
    </div>
    <div class="options">
      <div v-for="(item, i) in options" :key="item.name" class="option focusable"
        :style="{ '--tone': item.tone }" :aria-current="step === i + 1 ? 'step' : undefined"
        :class="{ quiet: step > 0 && step <= options.length && step !== i + 1 }">
        <component :is="item.icon" class="symbol" aria-hidden="true" />
        <strong>{{ item.name }}</strong>
        <span v-if="step > i" class="arrive">{{ item.goal }}</span>
      </div>
    </div>
    <strong v-if="step === 5" class="highlight arrive">Why? What trade-off would you accept?</strong>
  </div>
</template>

<style scoped>
.video .stage.priorities {
  top: 57px;
  display: grid;
  grid-template-columns: 1fr;
  grid-template-rows: 121px 190px 54px;
  gap: 21px;
  text-align: center;
}
.prompt { display: flex; align-items: center; justify-content: space-between }
.options {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}
.option {
  display: grid;
  grid-template-rows: 45px 40px 66px;
  justify-items: center;
  align-items: center;
  align-content: center;
  height: 184px;
  background: #122337;
  border: 2px solid #35506b;
  border-radius: 16px;
  font-size: 24px;
  line-height: 1.25;
}
.option[aria-current] { transform: scale(1.06); border-color: var(--tone) }
.symbol { font-size: 40px; color: var(--tone) }
.option strong { font-size: 26px; color: var(--tone) }
.option span { max-width: 250px; text-wrap: balance }
.priorities .highlight { font-size: 30px }
</style>
