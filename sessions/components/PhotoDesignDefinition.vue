<script setup>
defineProps({ step: Number })

const decisions = [
  'Choose components',
  'Define responsibilities',
  'Connect components',
  'Trace data flow',
]
const captions = [
  'Which components do we need?',
  'What job does each one have?',
  'How do the components communicate?',
  'Where do the photo and its metadata go?',
  'Designing how components work together to meet system requirements.',
]
const stores = [
  { kind: 'cache', name: 'Cache', role: 'Faster reads', y: 33 },
  { kind: 'db', name: 'Database', role: 'Photo metadata', y: 121 },
  { kind: 'storage', name: 'Object storage', role: 'Photo files', y: 215 },
]
</script>

<template>
  <div class="stage definition">
    <div class="decisions">
      <div v-for="(label, i) in decisions" :key="label" class="decision focusable"
        :aria-current="step === i + 1 ? 'step' : undefined"
        :class="{ quiet: step < 5 && step !== i + 1 }">
        {{ label }}
      </div>
    </div>
    <svg viewBox="0 0 584 250" width="584" role="img" aria-label="One possible design for the photo app">
      <g v-if="step >= 3">
        <g class="focusable" :class="{ quiet: step === 4 }">
          <ScArrow :points="[[69,107],[125,107]]" color="#7dd3fc" :flow="step === 3" />
          <ScArrow v-for="y in [74,140]" :key="y" :points="[[191,107],[264,y]]"
            color="#5eead4" :flow="step === 3 && y === 74" :class="{ quiet: step === 3 && y === 140 }" />
        </g>
        <g class="focusable" :class="{ quiet: step === 3 }">
          <ScArrow v-for="y in [74,140]" :key="y" :points="[[328,y],[385,y === 74 ? 111 : 132]]"
            color="#f4c14a" :flow="step === 4 && y === 74" :class="{ quiet: step === 4 && y === 140 }" />
          <ScArrow :points="[[328,61],[385,33]]" color="#fb7185" :class="{ quiet: step === 4 }" />
          <ScArrow :points="[[36,140],[36,215],[385,215]]" color="#fb923c" :flow="step === 4" />
        </g>
      </g>
      <ScGlyph kind="user" :x="36" :y="107" />
      <text x="36" y="61">Client</text>
      <g class="focusable" :class="{ quiet: step === 4 }">
        <ScGlyph kind="lb" :x="158" :y="107" />
        <text x="158" y="61">Load balancer</text>
      </g>
      <text x="296" y="29">App servers</text>
      <ScGlyph v-for="y in [74,140]" :key="y" kind="app" :x="296" :y="y"
        :class="{ quiet: y === 140 && (step === 3 || step === 4) }" />
      <g v-if="step === 2" class="arrive roles">
        <text x="36" y="166">Uploads</text>
        <text x="158" y="166">Routes traffic</text>
        <text x="296" y="198">Run app code</text>
      </g>
      <g v-for="store in stores" :key="store.kind" class="focusable"
        :class="{ quiet: step === 3 || (step === 4 && store.kind === 'cache') }">
        <ScGlyph :kind="store.kind" :x="416" :y="store.y" :scale=".85" />
        <g style="text-anchor: start">
          <text x="449" :y="store.y + 5">{{ store.name }}</text>
          <text v-if="step === 2 || (step === 4 && store.kind !== 'cache')" class="roles"
            x="449" :y="store.y + 28">{{ store.role }}</text>
        </g>
      </g>
    </svg>
    <div class="conclusion">
      <div :key="step" class="arrive" :class="{ accent: step < 5 }">
        <strong v-if="step === 5" class="accent">Meet requirements</strong>
        {{ captions[step - 1] }}
      </div>
    </div>
  </div>
</template>

<style scoped>
.stage.definition {
  display: grid;
  grid-template-columns: 272px 584px;
  grid-template-rows: 250px 1fr;
  gap: 8px 24px;
}
.decisions { display: grid; gap: 12px }
.decision {
  padding: 9px 6px;
  font-size: 23px;
  font-weight: 600;
  text-align: center;
  border: 2px solid transparent;
  background: #16293f;
  border-radius: 10px;
}
.decision[aria-current] {
  transform: scale(1.05);
  border-color: var(--sc-lb);
  color: var(--sc-lb);
}
svg { font-size: 18px; font-weight: 600; fill: var(--sc-ink); text-anchor: middle }
.roles { font-weight: 400; fill: #b6c7dc }
.conclusion {
  grid-column: 1 / -1;
  border-top: 1px solid #35506b;
  text-align: center;
  align-self: stretch;
  display: grid;
  align-items: center;
  font-size: 24px;
}
.conclusion strong { display: block; font-size: 25px }
</style>
