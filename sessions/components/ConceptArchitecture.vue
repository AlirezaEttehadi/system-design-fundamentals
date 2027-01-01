<script setup>
defineProps({ step: Number })
const captions = [
  'Microservices separate business capabilities into independent services.',
  'Teams can deploy and scale separately. Network calls make debugging harder.',
  'A message queue lets Service B send work without waiting for the worker.',
  'The queue buffers bursts of work until consumers can process the messages.',
  'Rate limiting protects the API and keeps access fair.',
  'Over the limit, the client receives HTTP 429 Too Many Requests.',
  'An API gateway gives clients one entry point for multiple services.',
  'The gateway handles authentication, routing, rate limits and request changes.',
  'The gateway manages incoming requests. The queue separates background work.',
]
const nodes = [
  ['user', 'Client', 55, 108, [4,5,6,7]],
  ['lb', 'API gateway', 242, 108, [4,5,6,7]],
  ['app', 'Service A', 446, 42, [0,1,6]],
  ['app', 'Service B', 446, 164, [0,1,2,3]],
  ['queue', 'Message queue', 638, 164, [2,3]],
  ['worker', 'Worker', 817, 164, [3]],
]
const routes = [
  [[[89,108],[208,108]], '#7dd3fc', [4,6,7]],
  [[[276,98],[412,42]], '#5eead4', [6]],
  [[[276,118],[412,164]], '#5eead4', []],
  [[[480,164],[604,164]], '#d8b4fe', [2]],
  [[[672,164],[783,164]], '#34d399', [3]],
]
</script>

<template>
  <div class="scene">
    <svg viewBox="0 0 880 225" :aria-label="captions[step]" role="img">
      <g v-for="([kind, label, x, y, steps]) in nodes" :key="label"
        class="focusable" :class="{ soft: step !== 8 && !steps.includes(step) }">
        <ScGlyph :kind="kind" :x="x" :y="y" :label="label" :label-size="20" />
      </g>
      <g v-for="([points, color, steps], i) in routes" :key="i">
        <PhotoFlow v-if="steps.includes(step)" :key="step" :points="points" :phase="step === 6 ? i : 0"
          :hops="step === 6 ? 2 : 1" :color="color" />
        <ScArrow v-else-if="step !== 5 || i" :points="points" :color="color" :no-head="i < 3" :opacity="step === 8 ? .85 : .4" />
      </g>
      <g v-if="step === 5">
        <PhotoFlow :points="[[208,108],[89,108]]" color="#fb7185" :phase="0" :hops="1" />
        <text x="148" y="92" fill="#fb7185">429</text>
      </g>
      <text v-if="step === 2" x="542" y="147" fill="#d8b4fe">Message</text>
      <text v-if="step === 3" x="727" y="147" fill="#34d399">Message</text>
      <text v-if="step === 4 || step === 6" x="147" y="92" fill="#7dd3fc">Request</text>
      <text x="686" y="62" fill="#d8b4fe" v-if="step === 2 || step === 3 || step === 8">Asynchronous work</text>
      <text x="234" y="46" fill="#5eead4" v-if="step === 4 || step === 5">Rate limit</text>
      <text x="224" y="34" fill="#5eead4" v-if="step === 7">Shared policies</text>
    </svg>
    <div class="cue">{{ captions[step] }}</div>
  </div>
</template>

<style scoped>
text { text-anchor: middle; font-size: 20px; font-weight: 600 }
</style>
