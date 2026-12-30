<script setup>
import PhotoArchitecture from './PhotoArchitecture.vue'

defineProps({ step: Number })

const examples = [
  { problem: 'Reads overload the database', option: 'Cache or read replicas' },
  { problem: 'Photos load slowly', option: 'CDN' },
  { problem: 'Background work delays requests', option: 'Message queue' },
]
</script>

<template>
  <PhotoArchitecture v-if="step === 0" overview-caption="Do we need all of this on day one?" />
  <div v-else class="stage growth">
    <div class="columns headings">
      <span>Observed problem</span>
      <span>Possible solution</span>
    </div>
    <div v-for="(example, i) in examples.slice(0, step)" :key="example.problem"
      class="columns example focusable" :class="{ quiet: step <= examples.length && step !== i + 1 }"
      :aria-current="step === i + 1 ? 'step' : undefined">
      <span>{{ example.problem }}</span>
      <svg width="64" viewBox="0 0 72 26" aria-hidden="true">
        <ScArrow :points="[[3,13],[68,13]]" color="#f4c14a" />
      </svg>
      <strong class="accent">{{ example.option }}</strong>
    </div>
    <strong v-if="step > examples.length" class="takeaway highlight">
      Start simple. Add components when the system needs them.
    </strong>
  </div>
</template>

<style scoped>
.stage.growth {
  display: grid;
  grid-template-rows: 44px repeat(3, 73px) 1fr;
  grid-template-columns: 1fr;
  gap: 0;
  align-items: stretch;
}
.columns {
  display: grid;
  grid-template-columns: 420px 94px 1fr;
  padding: 0 16px;
  align-items: center;
  justify-items: start;
}
.headings { color: #b6c7dc; font-size: 22px; font-weight: 600 }
.headings > :last-child { grid-column: 3 }
.example { border-top: 1px solid #35506b }
.example > :is(span, strong) {
  transform-origin: left center;
  transition: transform .3s ease;
}
.example[aria-current] > :is(span, strong) { transform: scale(1.055) }
.example strong { animation: reveal .25s ease-out .24s backwards }
.takeaway {
  align-self: end;
  text-align: center;
  font-size: 26px;
  animation: reveal .3s ease-out;
}
@keyframes reveal {
  from { opacity: 0 }
  to { opacity: 1 }
}
</style>
