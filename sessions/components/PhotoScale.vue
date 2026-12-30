<script setup>
defineProps({ step: Number })

const problems = [
  { name: 'Storage', impact: 'Photos fill the disk', color: 'var(--sc-storage)' },
  { name: 'Availability', impact: 'Everyone loses access', color: 'var(--sc-bad)' },
  { name: 'Latency', impact: 'Distant users wait', color: 'var(--sc-user)' },
  { name: 'Traffic spikes', impact: 'Server overload', color: 'var(--sc-db)' },
]
</script>

<template>
  <div class="stage">
    <div v-if="!step" class="stack">
      <div>
        <div class="display" style="font-size: 52px">A few thousand</div>
        <div class="accent" style="font-size: 32px">users</div>
      </div>
      <div class="rule"></div>
      <div>One server runs the whole app.</div>
    </div>
    <div v-else class="growth">
      <div class="comparison">
        <div><strong>A few thousand</strong><br>users</div>
        <svg width="48" height="24"><ScArrow :points="[[2,12],[46,12]]" color="#f4c14a" /></svg>
        <div class="accent arrive"><strong>10 million</strong><br>daily users</div>
      </div>
      <div v-if="step === 1" class="arrive unchanged">Still just one server.</div>
      <div v-for="(problem, i) in problems.slice(0, step - 1)" :key="problem.name"
        class="problem" :style="{ '--tone': problem.color }"
        :aria-current="step === i + 2 ? 'step' : undefined"
        :class="{ quiet: step <= 5 && step !== i + 2 }">
        <strong>{{ problem.name }}</strong>
        <span>{{ problem.impact }}</span>
      </div>
    </div>
    <svg viewBox="0 0 450 320" width="450" role="img"
      :aria-label="problems[step - 2]?.impact || 'App code, database and photo files on one machine'">
      <ScGlyph kind="user" :x="step === 4 ? 36 : 65" :y="155" label="Users" :label-size="20" />
      <g v-if="step === 3" stroke="#f87171" stroke-width="4" stroke-linecap="round">
        <path d="M101 155H128M178 155H204" stroke-dasharray="6 7" />
        <path d="M141 143L165 167M165 143L141 167" />
      </g>
      <g v-else-if="step === 4">
        <ScArrow :points="[[73,132],[204,132]]" color="#7dd3fc" label="Request" :label-size="18" />
        <ScArrow :points="[[204,179],[73,179]]" color="#5eead4" label="Photo" :ly="26" :label-size="18" />
        <circle class="packet" cx="73" cy="132" r="6" fill="#7dd3fc" />
        <circle class="packet response" cx="204" cy="179" r="6" fill="#5eead4" />
        <text x="106" y="74" text-anchor="middle" fill="#7dd3fc">Long distance</text>
      </g>
      <g v-else-if="step === 5">
        <g v-for="(offset, i) in [0,-1,1,-2,2,-3,3]" :key="offset"
          class="burst" :style="{ animationDelay: i * .15 + 's' }">
          <ScArrow :points="[[101,155+offset*7],[204,155+offset*32]]" color="#f4c14a" flow />
        </g>
      </g>
      <ScArrow v-else :points="[[101,155],[204,155]]" color="#7dd3fc" flow />
      <g>
        <rect x="214" y="12" width="232" height="297" rx="24" fill="#121f32"
          :stroke="step === 3 ? '#f87171' : step === 5 ? '#f4c14a' : '#697db0'" stroke-width="2" />
        <text x="330" y="49" text-anchor="middle" :fill="step === 3 ? '#f87171' : '#eaf0f8'">
          {{ step === 3 ? 'Server offline' : 'One server' }}
        </text>
        <g v-for="(kind,i) in ['app','db','storage']" :key="kind" :transform="'translate(255 '+(89+62*i)+')'">
          <ScGlyph :kind="kind" :scale=".86" :state="step === 3 ? 'dim' : 'normal'" />
          <text x="41" y="7" :fill="['#a5b4fc','#f4c14a','#fb923c'][i]">{{ ['App code','Database','Photos'][i] }}</text>
        </g>
        <g v-if="step === 2" fill="#fb923c">
          <text x="330" y="265" text-anchor="middle">Disk usage</text>
          <rect x="234" y="278" rx="5" width="192" height="10" fill="#34445a" />
          <rect class="capacity" x="234" y="278" rx="5" width="192" height="10" />
        </g>
        <text v-else-if="step === 5" class="burst" style="animation-delay: 1s" x="330" y="280" text-anchor="middle" fill="#f4c14a">Overloaded</text>
        <text v-else-if="step === 3" x="330" y="280" text-anchor="middle" fill="#f87171">No access</text>
      </g>
    </svg>
  </div>
</template>

<style scoped>
.growth {
  width: 394px;
  height: 320px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.comparison {
  display: flex;
  align-items: center;
  justify-content: space-between;
  text-align: center;
  font-size: 21px;
  line-height: 1.15;
  padding: 0 12px 10px;
}
.comparison strong { font-size: 26px }
.unchanged { margin: auto; font-size: 28px }
.problem {
  display: grid;
  grid-template-columns: 145px 1fr;
  align-items: center;
  padding: 0 12px;
  height: 50px;
  background: #16293f;
  border: 2px solid transparent;
  border-radius: 10px;
  font-size: 20px;
  transition: transform .3s ease, opacity .3s ease, border-color .3s ease;
}
.problem strong { color: var(--tone); font-size: 21px }
.problem[aria-current] {
  border-color: var(--tone);
  transform: scale(1.06);
}
.problem.quiet { opacity: .78 }
text { font-size: 21px; font-weight: 600 }
.capacity { animation: fill-disk 1.2s ease-out }
@keyframes fill-disk { from { width: 40px } to { width: 192px } }
.burst { animation: add-request .2s ease-out backwards }
@keyframes add-request { from { opacity: 0 } to { opacity: 1 } }
.packet { animation: travel 3.6s linear infinite both }
.response { animation-delay: 1.8s; --distance: -131px }
@keyframes travel {
  0%, 50%, 100% { opacity: 0 }
  4%, 46% { opacity: 1 }
  50%, 100% { transform: translateX(var(--distance, 131px)) }
}
</style>
