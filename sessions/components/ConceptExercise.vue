<script setup>
defineProps({ step: Number })
const cases = [
  ['Read-heavy app', 'Caching, indexing, read replicas, denormalization'],
  ['Real-time updates', 'WebSockets, webhooks, scaling stateful connections'],
  ['Users worldwide', 'DNS, latency, CDNs, edge caching'],
  ['Independent teams', 'Microservices, an API gateway, message queues'],
]
</script>

<template>
  <div class="stage practice">
    <div v-for="([name, options], i) in cases" :key="name" class="case"
      :class="{ active: step === i+1, dim: step && step < 5 && step !== i+1 }">
      <strong>{{ name }}</strong><span>{{ options }}</span>
    </div>
    <div class="question">{{ step === 5 ? 'Why start there? Which trade-off would you accept?' : 'Choose a starting point for each situation.' }}</div>
  </div>
</template>

<style scoped>
.stage.practice { display: grid; grid-template-rows: repeat(4, 1fr) 58px; gap: 0 }
.case { height: 100%; width: 880px; display: grid; grid-template-columns: 255px 1fr; align-items: center; border-bottom: 1px solid #365069; padding-left: 14px; font-size: 23px; transition: opacity .3s, background .3s }
.case strong { color: var(--sc-user); font-size: 24px }
.active { background: #162b40; box-shadow: inset 4px 0 var(--sc-user) }
.dim { opacity: .72 }
.question { text-align: center; color: var(--sc-db); padding-top: 10px }
</style>
