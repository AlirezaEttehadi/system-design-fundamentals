<script setup>
import PhotoPost from './PhotoPost.vue'

defineProps({ step: Number })
const steps = ['Clarify requirements', 'Estimate scale', 'Sketch the design', 'Explore key details']
</script>

<template>
  <div class="stage interview-steps">
    <div class="stack sequence">
      <div v-for="(label, i) in steps" :key="label" class="step focusable"
        :class="{ accent: step === i + 1, quiet: step > 0 && step <= steps.length && step !== i + 1 }">
        <span class="sc-mono">0{{ i + 1 }}</span>{{ label }}
      </div>
    </div>
    <div class="pane">
      <div :key="step" class="arrive example">
        <template v-if="step === 0">
          <PhotoPost style="width: 138px" />
          <strong>How would you design<br>a photo-sharing app?</strong>
        </template>
        <template v-else-if="step === 1">
          <div><b>What can people do?</b><br>Upload photos, follow people,<br>like posts and open their feed.</div>
          <div><b>How fast should the feed open?</b><br>In under 200 ms.</div>
        </template>
        <template v-else-if="step === 2">
          <div><b>How many users?</b><br>10 million a day</div>
          <b>How many requests per second?</b>
          <b>How much storage for photos?</b>
        </template>
        <template v-else-if="step === 3">
          <b>How does a photo upload work?</b>
          <svg width="460" viewBox="0 0 460 225">
            <ScGlyph kind="user" :x="40" :y="72" label="Phone" label-pos="above" :label-size="19" />
            <ScGlyph kind="app" :x="217" :y="72" label="App server" label-pos="above" :label-size="19" />
            <ScGlyph kind="db" :x="392" :y="72" label="Database" label-pos="above" :label-size="19" />
            <ScGlyph kind="storage" :x="392" :y="161" label="Object storage" :label-size="18" />
            <ScArrow :points="[[73,72],[184,72]]" label="Request" :label-size="18" color="#7dd3fc" />
            <ScArrow :points="[[250,72],[359,72]]" label="Metadata" :label-size="18" color="#f4c14a" />
            <ScArrow :points="[[40,105],[40,161],[359,161]]" color="#fb923c" />
            <text x="200" y="149" fill="#fb923c" text-anchor="middle" style="font-size: 19px">Photo file</text>
          </svg>
        </template>
        <template v-else-if="step === 4">
          <b>Where should we go deeper?</b>
          <div>How does the upload work?<br>How do we store photo details?<br>What if a server fails?</div>
          <div><b>Should we cache the feed?</b><br>Faster reads, possibly stale posts.</div>
        </template>
        <strong v-else class="highlight">Explain each choice<br>and its trade-offs.</strong>
      </div>
    </div>
  </div>
</template>

<style scoped>
.video .stage.interview-steps {
  display: grid;
  grid-template-columns: 356px 1fr;
  gap: 24px;
  align-items: stretch;
}
.video .sequence { gap: 20px }
.step {
  display: flex;
  align-items: center;
  gap: 15px;
  width: fit-content;
  font-size: 25px;
  font-weight: 600;
  transform-origin: left center;
}
.step span { font-size: 20px }
.step.accent { transform: scale(1.07) }
.pane {
  display: flex;
  align-items: center;
  padding-left: 32px;
  border-left: 1px solid #35506b;
}
.example {
  display: grid;
  gap: 22px;
  font-size: 25px;
  line-height: 1.35;
}
.example strong { font-size: 34px; line-height: 1.2 }
.example b { color: #7dd3fc; font-weight: 600 }
</style>
