<script setup>
import Clock from '~icons/ph/clock'
import Code from '~icons/ph/code'
import Diagram from '~icons/ph/tree-structure'
import PhotoPost from './PhotoPost.vue'

defineProps({ step: Number })
</script>

<template>
  <div v-if="step < 2" class="stage prompt">
    <PhotoPost style="width: 225px" />
    <div class="brief">
      <div class="caption duration"><Clock aria-hidden="true" /> Typically 45–60 minutes</div>
      <strong>How would you design<br>a photo-sharing app?</strong>
      <div v-if="step === 1" class="other arrive">
        <div class="caption">Other open-ended prompts</div>
        <div>A URL shortener <span class="accent">·</span> A chat app</div>
      </div>
    </div>
  </div>

  <div v-else-if="step === 2" class="stage compare interview-compare">
    <div class="stack arrive">
      <Code class="highlight" aria-hidden="true" />
      <strong>Algorithm interview</strong>
      <div>Write code to solve a problem<br>and pass the test cases.</div>
    </div>
    <div class="stack arrive">
      <Diagram class="accent" aria-hidden="true" />
      <strong>System design interview</strong>
      <div>Propose a design and explain<br>your choices and trade-offs.</div>
    </div>
  </div>

  <div v-else class="stage criteria">
    <strong>What the interviewer listens for</strong>
    <div class="points focusable" :class="{ quiet: step === 4 }">
      <div v-for="(item, i) in ['How you reason', 'How clearly you explain a decision', 'Which trade-offs you consider']"
        :key="item" class="point arrive">
        <span class="sc-mono accent">0{{ i + 1 }}</span>{{ item }}
      </div>
    </div>
    <strong v-if="step === 4" class="takeaway highlight arrive">Several designs can work. Your reasoning matters.</strong>
  </div>
</template>

<style scoped>
.stage.prompt {
  display: grid;
  grid-template-columns: 284px 1fr;
  gap: 48px;
}
.prompt > :first-child { justify-self: center }
.brief { display: grid; grid-template-rows: 40px 128px 78px }
.duration { display: flex; align-items: center; gap: 10px }
.brief strong { font-size: 41px; line-height: 1.16; letter-spacing: -.025em }
.other { border-top: 1px solid #35506b; padding-top: 12px }
.other span { margin: 0 10px }
.interview-compare { text-align: center }
.interview-compare svg { font-size: 57px; align-self: center }
.interview-compare strong, .criteria strong { font-size: 30px }
.stage.criteria {
  display: grid;
  grid-template-columns: 1fr;
  grid-template-rows: 52px 195px 1fr;
  gap: 0;
}
.points { font-size: 27px }
.point { display: flex; gap: 28px; align-items: center; height: 62px }
.point + .point { border-top: 1px solid #35506b }
.point span { font-size: 21px }
.criteria .takeaway { align-self: end; text-align: center }
</style>
