<script setup>
import { groups } from './conceptGroups.js'

defineProps({ cover: Boolean, recap: Boolean, summary: Boolean, step: Number })
</script>

<template>
  <div v-if="cover" class="stage full-height">
    <div class="stack" style="gap: 28px">
      <div class="chapter">System Design Fundamentals</div>
      <h1 style="font-size: 72px; line-height: 1.15">System Design<br><span class="accent">Concepts</span></h1>
      <div style="font-size: 27px">How 30 concepts fit into six groups</div>
    </div>
    <div class="index">
      <div v-for="g in groups" :key="g.name" class="band" :style="{ color: g.color }">
        <div class="ticks"><i v-for="n in g.terms.length" :key="n" /></div>
        {{ g.name }}<b>{{ g.terms.length }}</b>
      </div>
    </div>
  </div>
  <div v-else-if="summary" class="stage summary">
    <div class="checklist">
      <div v-for="g in groups" :key="g.name" class="band" :style="{ color: g.color }">
        <b>{{ g.verb }}</b><span>{{ g.name }}</span>
      </div>
    </div>
    <div class="application">
      <div class="caption">The read-heavy app</div>
      <strong>More reads than writes</strong>
      <svg viewBox="0 0 380 104">
        <ScGlyph kind="db" :x="93" :y="37" label="Indexing" :label-size="21" />
        <ScGlyph kind="cache" :x="287" :y="37" label="Caching" :label-size="21" />
      </svg>
      <div>Choose a starting point based on how people read the data.</div>
    </div>
  </div>
  <div v-else class="stage map">
    <div v-for="(g, i) in groups" :key="g.verb" class="line"
      :class="{ current: step === i, mutedRow: step < 6 && step !== i }"
      :style="{ '--tone': g.color }">
      <b>0{{ i + 1 }}</b><strong>{{ g.verb }}</strong>
      <span>{{ g.name }}</span><span>{{ recap ? g.goal : g.task }}</span>
    </div>
  </div>
</template>

<style scoped>
.index { width: 390px }
.checklist { width: 412px }
.summary .band { grid-template-columns: 160px 1fr; height: 53px }
.summary .band b { text-align: left; font-size: 24px }
.summary .band span { color: var(--sc-ink) }
.application { width: 422px; padding-left: 38px; border-left: 1px solid #405876; text-align: center }
.application strong { display: block; margin: 6px 0 26px; font-size: 32px }
.application svg { margin-bottom: 18px }
.band { display: grid; grid-template-columns: 98px 1fr 25px; align-items: center; height: 58px; font-size: 21px; font-weight: 600 }
.band + .band, .line + .line { border-top: 1px solid #30445a }
.band b { text-align: right; font-size: 23px }
.ticks { display: flex; gap: 4px }
.ticks i { width: 8px; height: 26px; border-radius: 2px; background: currentColor }
.stage.map { display: grid; grid-template-rows: repeat(6, 1fr); align-items: stretch; gap: 0 }
.line { display: grid; width: 880px; grid-template-columns: 48px 178px 248px 1fr; align-items: center; font-size: 21px; transition: opacity .3s, background .3s }
.line b { font-size: 18px; text-align: center }
.line strong { font-size: 25px }
.line b, .line strong { color: var(--tone) }
.line span:last-child { color: #c8daed }
.current { box-shadow: inset 4px 0 var(--tone); background: #162b40 }
.mutedRow { opacity: .72 }
</style>
