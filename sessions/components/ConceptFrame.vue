<script setup>
import { computed } from 'vue'
import { groups } from './conceptGroups.js'

const props = defineProps({ group: Number, focus: Array })
const item = computed(() => groups[props.group - 1])
</script>

<template>
  <div class="concept-frame" :style="{ '--tone': item.color }">
    <div class="verbs">
      <span v-for="g in groups" :key="g.verb" :class="{ here: g === item }">{{ g.verb }}</span>
    </div>
    <div class="stage">
      <slot>
        <div class="terms" :class="{ storage: group === 3 }">
          <div v-for="[id, name, meaning, task] in item.terms" :key="id"
            class="term" :class="{ lit: focus?.includes(id), soft: focus?.length && !focus.includes(id) }">
            <b v-if="group === 3">{{ task }}</b><small>{{ id }}</small>
            <strong>{{ name }}</strong><span>{{ meaning }}</span>
          </div>
        </div>
      </slot>
    </div>
  </div>
</template>

<style>
.concept-frame .verbs {
  position: absolute; top: 34px; right: 50px; display: flex; gap: 17px;
  color: #a6b9d1; font-size: 18px; line-height: 24px;
}
.concept-frame .here { color: var(--tone); font-weight: 600; border-bottom: 2px solid }
.concept-frame .stage { display: block }
.concept-frame .terms { height: 100%; display: grid; grid-auto-rows: 1fr }
.concept-frame .term {
  display: grid; align-items: center; grid-template-columns: 58px 300px 1fr;
  font-size: 21px; line-height: 1.18; transition: opacity .3s, background .3s;
}
.concept-frame .term + .term { border-top: 1px solid #30445a }
.concept-frame .term small { color: var(--tone); text-align: center; font-size: 19px }
.concept-frame .term strong { color: var(--tone); font-size: 23px; font-weight: 600 }
.concept-frame .term b { font-size: 19px; padding-left: 12px }
.concept-frame .storage .term { grid-template-columns: 115px 52px 237px 1fr }
.concept-frame .lit { box-shadow: inset 4px 0 var(--tone); background: #152d42 }
.concept-frame .soft { opacity: .72 }
.concept-frame .scene {
  display: flex; height: 100%; flex-direction: column; align-items: stretch;
  justify-content: center; gap: 19px;
}
.concept-frame .explain { font-size: 25px; line-height: 1.24; text-align: center }
.concept-frame strong { color: var(--tone) }
.concept-frame .cue {
  display: grid; place-items: center; text-align: center; min-height: 62px;
  padding: 0 10px; border-top: 1px solid #3d5670; font-size: 23px; line-height: 1.25;
}
.concept-frame .feature { font-size: 32px; color: var(--tone); font-weight: 600 }
.concept-frame .mono { font: 19px/1.45 'JetBrains Mono', monospace; white-space: pre }
.concept-frame .pair { display: grid; grid-template-columns: 1fr 1fr; gap: 36px }
.concept-frame .pair > div {
  border-top: 3px solid #3d5670; padding: 14px 6px 0;
  display: grid; gap: 12px; align-content: start; transition: opacity .3s, border-color .3s;
}
.concept-frame .pair > .active { border-color: var(--tone) }
.concept-frame .pair > .active > strong { transform: scale(1.04); transform-origin: left }
.concept-frame .pair > div > strong { transition: transform .3s; transform-origin: left }
.concept-frame svg { display: block; overflow: visible }
.concept-frame svg text { font-family: inherit }
.concept-frame .note { font-size: 21px; color: #c0d2e7; line-height: 1.25 }
.concept-frame .pop { animation: concept-in .3s ease-out both }
@keyframes concept-in { from { opacity: 0 } }
</style>
