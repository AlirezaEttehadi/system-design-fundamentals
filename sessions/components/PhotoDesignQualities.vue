<script setup>
import { computed } from 'vue'
import PhotoQualityExample from './PhotoQualityExample.vue'

const props = defineProps({ step: Number })

const qualities = [
  {
    name: 'Scalability', color: 'var(--sc-user)', summary: 'More traffic and data',
    question: 'Can the app grow from a few thousand users to 10 million daily users?',
  },
  {
    name: 'Availability', color: 'var(--sc-lb)', summary: 'Access during failures',
    question: 'If a server goes down, can you still open your feed?',
  },
  {
    name: 'Reliability', color: 'var(--sc-worker)', summary: 'Correctness over time',
    question: 'Does your photo stay intact and appear exactly once in your feed?',
  },
  {
    name: 'Performance', color: 'var(--sc-db)', summary: 'Latency & throughput',
    question: 'Can the feed open in under 200 ms?',
    followUp: 'How much work can the system do per second?',
  },
  {
    name: 'Consistency', color: 'var(--sc-app)', summary: 'A shared view of data',
    question: 'Does everyone see the same up‑to‑date information about your post?',
  },
  {
    name: 'Maintainability', color: 'var(--sc-queue)', summary: 'Upkeep and changes',
    question: 'How easily can the team run, debug, update and extend the app?',
  },
  {
    name: 'Cost', color: 'var(--sc-storage)', summary: 'Resource use',
    question: 'Can we meet the app’s requirements without wasting resources?',
  },
]

const active = computed(() => qualities[props.step - 1])
</script>

<template>
  <div class="stage qualities">
    <div class="overview" role="list" aria-label="Seven design qualities">
      <div v-for="quality in qualities" :key="quality.name" role="listitem"
        class="quality focusable" :style="{ '--tone': quality.color }"
        :class="{ quiet: active && active !== quality }"
        :aria-current="active === quality ? 'step' : undefined">
        <strong>{{ quality.name }}</strong>
        <span>{{ quality.summary }}</span>
      </div>
    </div>
    <div class="example" :style="{ '--tone': active?.color }">
      <PhotoQualityExample :key="step" :quality="active?.name" />
      <div :key="'question-' + step" class="question">
        <div v-if="active" class="caption" :style="{ color: active.color }">
          {{ active.name }} · {{ step }} of {{ qualities.length }}
        </div>
        <div v-else class="caption">The photo-sharing app</div>
        <div v-if="active">
          {{ active.question }}
          <div v-if="active.followUp">{{ active.followUp }}</div>
        </div>
        <div v-else-if="step === 0">How well do all the parts work together?</div>
        <div v-else>What might we give up for a faster feed?</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.stage.qualities {
  flex-direction: column;
  align-items: stretch;
  gap: 16px;
}
.overview {
  --column-gap: 18px;
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 14px var(--column-gap);
}
.quality {
  flex: 0 0 calc((100% - 3 * var(--column-gap)) / 4);
  padding: 10px 0;
  text-align: center;
  border: 2px solid transparent;
  border-radius: 12px;
  background: #16293f;
}
.quality.focusable {
  transition: transform .3s ease, opacity .3s ease, border-color .3s ease, background-color .3s ease;
}
.quality strong {
  display: block;
  color: var(--tone);
  font-size: 25px;
}
.quality span {
  display: block;
  margin-top: 4px;
  font-size: 20px;
  letter-spacing: -.02em;
}
.quality[aria-current] {
  transform: scale(1.08);
  border-color: var(--tone);
  background-color: color-mix(in srgb, var(--tone) 12%, #16293f);
}
.quality.quiet { opacity: .88 }
.example {
  display: grid;
  grid-template-columns: 228px 1fr;
  align-items: center;
  gap: 26px;
  border-top: 1px solid #35506b;
  padding-top: 13px;
  font-size: 26px;
  text-wrap: balance;
}
.question {
  height: 100px;
  animation: fade-in-question .25s ease-out;
}
@keyframes fade-in-question {
  from { opacity: 0 }
  to { opacity: 1 }
}
.example .caption { margin-bottom: 5px }
</style>
