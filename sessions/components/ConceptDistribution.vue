<script setup>
defineProps({ topic: String, step: Number })
const decisions = [
  'A load balancer distributes requests. Each request goes to one server.',
  'Continuous health checks help keep traffic away from unhealthy servers.',
  'Replication copies writes from the primary to replicas for reads and failover.',
  'Replication lag means a replica may still return older data.',
  'Sharding splits data across nodes when one machine can’t keep up.',
  'A poor shard key can send too much work to one shard.',
  'More shards mean more operations work and harder cross-shard queries.',
  'Balance requests, copy data for reads or split data for capacity.',
]
const edge = [
  ['Request', 'A content delivery network (CDN) caches static files and media near users.'],
  ['Fetch on miss', 'If the edge has no copy, it asks the origin for the file.'],
  ['File', 'The edge receives the file and caches it.'],
  ['File', 'The edge delivers the file to the user.'],
  ['Cached file', 'The next user in the region can get a copy directly from the edge.'],
]
</script>

<template>
  <div v-if="topic === 'traffic'" class="scene">
    <div class="panels">
      <div :class="step < 2 || step === 7 ? 'active' : 'soft'">
        <strong>Load balancing</strong>
        <svg viewBox="0 0 274 138">
          <ScGlyph kind="lb" :x="43" :y="68" :scale=".9" />
          <ScGlyph kind="app" :x="220" :y="34" :scale=".84" />
          <ScGlyph kind="app" :x="220" :y="104" :scale=".84" :state="step === 1 ? 'hot' : 'normal'" />
          <ScArrow v-if="step !== 1" :points="[[74,76],[190,104]]" no-head color="#51677f" />
          <text v-else x="128" y="110" fill="#fb7185">Unhealthy</text>
          <PhotoFlow :points="[[74,60],[190,34]]" :phase="step < 2 ? 0 : -1" :hops="1" color="#5eead4" />
        </svg>
        <div class="note">Round robin or<br>least connections</div>
      </div>
      <div :class="step === 2 || step === 3 || step === 7 ? 'active' : 'soft'">
        <strong>Replication</strong>
        <svg viewBox="0 0 274 138">
          <ScGlyph kind="db" :x="48" :y="68" :scale=".9" label="Primary" :label-size="18" />
          <g v-for="y in [34,104]" :key="y">
            <ScGlyph kind="db" :x="220" :y="y" :scale=".84" :dashed="step === 3 && y === 104" />
            <PhotoFlow v-if="step === 2" :points="[[80,68],[190,y]]" :phase="0" :hops="1" color="#f4c14a" />
            <ScArrow v-else :points="[[80,68],[190,y]]" color="#f4c14a" :dashed="step === 3 && y === 104" />
          </g>
          <text v-if="step === 3" x="147" y="126" fill="#fb7185">Lag</text>
        </svg>
        <div class="note">Primary for writes<br>Replicas for reads</div>
      </div>
      <div :class="step >= 4 ? 'active' : 'soft'">
        <strong>Sharding</strong>
        <svg viewBox="0 0 274 138">
          <ScGlyph v-for="(label, i) in ['A–H','I–P','Q–Z']" :key="label" kind="db"
            :x="46+i*91" :y="68" :label="label" :label-size="19" :state="i === 1 && step === 5 ? 'hot' : 'normal'" />
          <text v-if="step === 5" x="137" y="24" fill="#fb7185">Hot shard</text>
        </svg>
        <div class="note">Different data on<br>each shard</div>
      </div>
    </div>
    <div class="cue">{{ decisions[step] }}</div>
  </div>

  <div v-else-if="topic === 'cap'" class="scene">
    <div class="explain">CAP · Consistency, availability and partition tolerance</div>
    <svg viewBox="0 0 880 74">
      <ScGlyph kind="db" :x="125" :y="36" />
      <ScGlyph kind="db" :x="755" :y="36" />
      <path d="M160 36 H310 M570 36 H720" stroke="#96b3cf" stroke-width="3" stroke-dasharray="8 5" />
      <text x="440" y="43" fill="#fb7185" style="font-size: 24px">Network partition</text>
    </svg>
    <div class="pair" :style="{ visibility: step ? 'visible' : 'hidden' }">
      <div :class="step === 2 ? 'soft' : 'active'">
        <strong>CP · Preserve consistency</strong>
        <span>Some requests may be rejected.</span>
      </div>
      <div :class="step === 1 ? 'soft' : 'active'">
        <strong>AP · Stay available</strong>
        <span>Responses may disagree.</span>
      </div>
    </div>
    <div class="cue">{{ step ? 'During a partition, we can’t guarantee both consistency and availability.' : 'What can we still guarantee when the two sides lose contact?' }}</div>
  </div>

  <div v-else-if="topic === 'cdn'" class="scene">
    <div class="explain">A <strong>CDN</strong> serves content from an edge server near the user.</div>
    <svg viewBox="0 0 880 155">
      <ScGlyph kind="user" :x="63" :y="75" label="User" :label-size="21" />
      <ScGlyph kind="cache" :x="356" :y="75" label="Edge cache" :label-size="21" />
      <ScGlyph kind="app" :x="812" :y="75" label="Origin" :label-size="21" :state="step > 2 ? 'dim' : 'normal'" />
      <text x="356" y="27" fill="#fb9bb0">{{ ['', 'Miss', 'Copy stored', 'Copy stored', 'Hit'][step] }}</text>
      <g :key="step">
        <PhotoFlow v-if="step === 4" :points="[[99,64],[320,64]]" :phase="0" :hops="2" color="#7dd3fc" />
        <PhotoFlow :points="step === 1 || step === 2 ? [[392,75],[776,75]] : [[99,step === 4 ? 89 : 75],[320,step === 4 ? 89 : 75]]"
          :reverse="step > 1" :phase="step === 4 ? 1 : 0" :hops="step === 4 ? 2 : 1" :color="step > 1 ? '#5eead4' : '#7dd3fc'" />
        <text v-if="step === 4" x="210" y="51" fill="#7dd3fc">Request</text>
        <text :x="step === 1 || step === 2 ? 584 : 210" :y="step === 4 ? 118 : 61" fill="#eaf0f8">{{ edge[step][0] }}</text>
      </g>
    </svg>
    <div class="cue">{{ edge[step][1] }}</div>
  </div>

  <div v-else class="scene">
    <div class="explain"><strong>Idempotency</strong> means repeating a request has no extra effect.</div>
    <div class="payment">
      <div v-for="(label, i) in ['First attempt', 'Retry after a timeout']" :key="label"
        :style="{ visibility: step >= i ? 'visible' : 'hidden' }">
        <div class="note">{{ label }}</div>
        <div class="mono">POST /payments<br>Idempotency-Key: <b>ord_9842</b></div>
      </div>
    </div>
    <div class="cue">{{ ['A lost response can leave the payment outcome unclear.', 'The retry carries the same idempotency key.', 'The server recognizes the same payment and avoids a second charge.'][step] }}</div>
  </div>
</template>

<style scoped>
.panels { display: grid; grid-template-columns: repeat(3, 1fr); gap: 29px; text-align: center }
.panels > div { border-top: 3px solid transparent; padding-top: 8px; transition: opacity .3s, border-color .3s }
.panels .active { border-color: var(--tone) }
text { text-anchor: middle; font-size: 20px }
.payment { display: grid; grid-template-columns: 1fr 1fr; gap: 30px; margin: 22px 0 }
.payment > div { padding: 15px 20px; background: #12253a; border-left: 3px solid var(--tone) }
.payment b { color: #ffce64 }
.payment .note { margin-bottom: 12px }
</style>
