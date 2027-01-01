<script setup>
import { computed } from 'vue'

const props = defineProps({ topic: String, step: Number })

const comparisons = {
  api: {
    headers: ['REST', 'GraphQL'],
    rows: [
      ['Request', 'Use resource URLs and HTTP methods', 'Choose fields in one query'],
      ['Fetching', 'GET /users/123\nGET /users/123/orders', 'query { user(id: "123") {\n  name orders { id }\n} }'],
      ['Benefits', 'Simple, stateless and easy to cache', 'Less extra data and fewer round trips'],
      ['Decision', 'A safe default for most designs', 'More flexible, harder to cache and resolve'],
    ],
    focus: [0, 1, 1, 2, 2, 0],
  },
  database: {
    headers: ['SQL', 'NoSQL'],
    rows: [
      ['Schema', 'Predefined structure', 'Often flexible as data evolves'],
      ['Priorities', 'ACID transactions and strong data integrity', 'Often designed to scale across machines'],
      ['Good fit', 'Complex joins across related tables', 'Eventual consistency may be acceptable'],
    ],
    focus: [0, 1, 2, 0],
  },
  scale: {
    headers: ['Vertical scaling', 'Horizontal scaling'],
    rows: [
      ['Change', 'Scale up with more CPU and RAM', 'Scale out with more machines'],
      ['Capacity', 'Limited by one machine', 'Can grow beyond one machine'],
      ['Failure', 'One point of failure', 'Better fault tolerance'],
      ['Complexity', 'No code or design rewrite', 'Stateless app servers and shared session storage'],
    ],
    focus: [0, 1, 1, 2, 2, 0],
  },
}
const data = computed(() => comparisons[props.topic])
const active = computed(() => data.value.focus[props.step])
</script>

<template>
  <div v-if="topic === 'updates'" class="scene">
    <div class="pair">
      <div v-for="(name, i) in ['WebSockets', 'Webhooks']" :key="name"
        :class="step === 4 || Math.floor(step / 2) === i ? 'active' : 'soft'">
        <strong class="feature">{{ name }}</strong>
        <div>{{ i ? 'An HTTP callback on an event' : 'One open, two-way connection' }}</div>
        <svg viewBox="0 0 410 102">
          <ScGlyph :kind="i ? 'app' : 'user'" :x="42" :y="42" :label="i ? 'Provider' : 'Client'" :label-size="19" />
          <ScGlyph :kind="i ? 'worker' : 'app'" :x="367" :y="42" :label="i ? 'Your API' : 'Server'" :label-size="19" />
          <PhotoFlow :phase="step === 4 || Math.floor(step / 2) === i ? 0 : -1" :hops="i ? 1 : 2"
            :points="[[77,36],[332,36]]" color="#7dd3fc" />
          <PhotoFlow v-if="!i" :phase="step < 2 || step === 4 ? 1 : -1" :hops="2"
            :points="[[332,59],[77,59]]" color="#5eead4" />
          <text x="204" y="24" text-anchor="middle" fill="#eaf0f8" style="font-size: 19px">{{ i ? 'POST /webhook' : 'After HTTP upgrade' }}</text>
        </svg>
        <div class="note" :class="{ detail: step === i*2 }">{{ i ? 'System integrations without polling' : 'Chat, live scores and shared editing' }}</div>
        <div class="note" :class="{ detail: step === i*2+1 }">{{ i ? 'Plan for retries, logs and idempotency.' : 'Stateful connections complicate scaling.' }}</div>
      </div>
    </div>
  </div>

  <div v-else-if="topic === 'stores'" class="stores">
    <div v-for="([kind, example, fit], i) in [
      ['Relational', 'PostgreSQL, MySQL', 'Structured data with relationships'],
      ['Document', 'MongoDB', 'Documents with flexible structures'],
      ['Key–value', 'Redis, DynamoDB', 'Fast lookups by key'],
      ['Graph', 'Neo4j', 'Complex relationships'],
    ]" :key="kind" :class="{ soft: step < 4 && step !== i, lit: step === i }">
      <strong>{{ kind }}</strong><span>{{ example }}</span><span class="note">{{ fit }}</span>
    </div>
  </div>

  <div v-else-if="topic === 'api' && !step" class="scene">
    <div class="feature">API · Application Programming Interface</div>
    <div>A contract between software components</div>
    <div class="menu">
      <span>Restaurant menu</span><strong>What you can order</strong><strong>What you’ll get</strong>
      <span>API contract</span><strong>What you can request</strong><strong>What comes back</strong>
    </div>
  </div>

  <div v-else class="table" :class="topic">
    <div class="row heading">
      <span>{{ topic === 'api' ? 'API style' : topic === 'database' ? 'Typical fit' : 'Approach' }}</span>
      <div v-for="(name, i) in data.headers" :key="name" :class="{ soft: active && active !== i+1, lit: active === i+1 }">
        <strong>{{ name }}</strong>
        <svg v-if="topic === 'scale'" viewBox="0 0 135 62" width="135">
          <ScGlyph v-if="!i" :x="67" :y="31" />
          <ScGlyph v-for="n in i ? 3 : 0" :key="n" :x="n * 44 - 21" :y="31" :scale=".61" />
        </svg>
      </div>
    </div>
    <div v-for="([kind, ...values], r) in data.rows" :key="kind" class="row">
      <span>{{ kind }}</span>
      <div v-for="(value, i) in values" :key="value"
        :class="{ soft: active && active !== i+1, mono: topic === 'api' && r === 1,
          lit: topic === 'api' && (step === 2 && r === 1 && !i || step === 4 && r === 3 && i)
            || topic === 'scale' && (step === 2 && r === 2 && !i || step === 4 && r === 3 && i) }">{{ value }}</div>
    </div>
    <div v-if="topic === 'database'" class="cue">
      <span :key="step" class="pop">{{ [
        'The choice depends on the data and how we use it.',
        'ACID means atomicity, consistency, isolation and durability.',
        'Flexibility and horizontal scaling may matter more for this workload.',
        'One system can use both kinds of database.',
      ][step] }}</span>
    </div>
  </div>
</template>

<style scoped>
.pair .note { border-left: 3px solid transparent; padding-left: 9px; transition: border-color .3s, color .3s }
.pair .detail { color: #eaf0f8; border-color: var(--tone) }
.table, .stores { height: 100%; display: grid }
.row { display: grid; grid-template-columns: 162px 359px 359px; align-items: stretch; font-size: 22px; line-height: 1.17 }
.row > *, .stores > div { display: flex; align-items: center; padding: 4px 12px; transition: opacity .3s, background .3s }
.row + .row, .stores > div + div { border-top: 1px solid #30445a }
.heading > div { justify-content: space-between; font-size: 28px }
.scale .heading > div { font-size: 23px }
.row > span { font-size: 20px; color: #b8cde4 }
.row .mono { font-size: 18px; line-height: 1.22; color: #a3f5e7 }
.stores > div { display: grid; grid-template-columns: 196px 250px 1fr; font-size: 24px }
.menu { display: grid; grid-template-columns: 244px 302px 1fr; border-top: 1px solid #415771; padding-top: 24px; row-gap: 15px; margin-top: 26px }
</style>
