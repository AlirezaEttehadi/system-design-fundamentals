<script setup>
import { groups } from './conceptGroups.js'

defineProps({ cover: Boolean, recap: Boolean, summary: Boolean, step: Number })
</script>

<template>
  <div v-if="cover" class="stage full-height">
    <div class="stack" style="gap: 28px">
      <div class="chapter">System Design Fundamentals</div>
      <h1 style="font-size: 59px; line-height: 1.22">Core Concepts of<br><span class="accent">System Design</span></h1>
      <div style="font-size: 27px">How to match a design choice<br>to the problem it solves</div>
    </div>
    <div class="example">
      <div class="caption">The interview problem</div>
      <strong>A read-heavy app</strong>
      <svg viewBox="0 0 380 132" role="img" aria-label="The app reads data more often than it writes it.">
        <ScGlyph kind="app" :x="47" :y="60" label="App" :label-size="21" />
        <ScGlyph kind="db" :x="326" :y="60" label="Database" :label-size="21" />
        <ScArrow :points="[[84,46],[289,46]]" label="More reads" color="#5eead4" :label-size="20" />
        <ScArrow :points="[[84,74],[289,74]]" label="Fewer writes" color="#a5b4fc" :label-size="20" :ly="28" />
      </svg>
    </div>
  </div>
  <div v-else-if="summary" class="stage summary">
    <div class="checklist">
      <div v-for="g in groups" :key="g.name" class="band" :style="{ color: g.color }">
        <b>{{ g.verb }}</b><span>{{ g.name }}</span>
      </div>
    </div>
    <div class="example">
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
      :class="{ current: step === i, mutedRow: step < groups.length && step !== i }"
      :style="{ '--tone': g.color }">
      <strong>{{ g.verb }}</strong>
      <span>{{ g.name }}</span><span>{{ recap ? g.goal : g.task }}</span>
    </div>
  </div>
</template>

<style scoped>
.checklist { width: 420px }
.band { display: grid; align-items: center; grid-template-columns: 158px 1fr; height: 46px; font-size: 21px; font-weight: 600 }
.band b { font-size: 23px }
.band span { color: var(--sc-ink) }
.example { width: 420px; padding-left: 38px; border-left: 1px solid #405876; text-align: center }
.full-height .example { width: 380px; padding-left: 26px }
.example strong { display: block; margin: 6px 0 26px; font-size: 32px }
.example svg { margin-bottom: 18px }
.band + .band, .line + .line { border-top: 1px solid #30445a }
.stage.map { display: grid; grid-auto-rows: 1fr; align-items: stretch; gap: 0 }
.line { display: grid; width: 880px; padding-left: 16px; grid-template-columns: 172px 258px 1fr; align-items: center; font-size: 21px; transition: opacity .3s, background .3s }
.line strong { font-size: 24px; color: var(--tone) }
.line span:last-child { color: #c8daed }
.current { box-shadow: inset 4px 0 var(--tone); background: #162b40 }
.mutedRow { opacity: .72 }
</style>
