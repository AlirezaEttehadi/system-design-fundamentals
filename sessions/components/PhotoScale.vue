<script setup>
defineProps({ step: Number })
</script>

<template>
  <div class="stage">
    <div class="stack" style="width: 392px">
      <div :key="step === 0" class="arrive">
        <div class="caption">Example audience</div>
        <div class="display" style="margin: 9px 0 7px" :style="{ fontSize: step ? '72px' : '52px' }">{{ step ? '10 million' : 'A few thousand' }}</div>
        <div class="accent" style="font-size: 32px">{{ step ? 'daily users' : 'users' }}</div>
      </div>
      <div class="rule"></div>
      <div :key="step" class="arrive" style="min-height: 66px">
        {{ ['One server runs the whole app.', 'What if this server crashes?', 'Everyone loses access to the app.', 'Distant users wait for photos.', 'A traffic spike can overwhelm the server.'][step] }}
      </div>
    </div>
    <svg viewBox="0 0 450 320" width="450" role="img" aria-label="App code, database and photo files on one machine">
      <g class="focusable" :style="{ transform: step === 3 ? 'translateX(-44px)' : 'none' }">
        <ScGlyph kind="user" :x="82" :y="155" label="Users" :label-size="20" />
      </g>
      <ScArrow v-if="step !== 2" :points="[[step === 3 ? 73 : 118,155],[191,155]]" color="#7dd3fc" flow />
      <g v-if="step === 4">
        <ScArrow v-for="y in [91,119,191,219]" :key="y" :points="[[117,y],[191,y]]" flow color="#f4c14a" />
      </g>
      <g v-if="step === 2" stroke="#fb7185" stroke-width="5" stroke-linecap="round">
        <path d="M142 141l28 28M170 141l-28 28" />
      </g>
      <g>
        <rect x="200" y="12" width="242" height="297" rx="24" fill="#121f32" :stroke="step === 2 ? '#fb7185' : '#697db0'" stroke-width="2" />
        <text x="321" y="52" text-anchor="middle" :fill="step === 2 ? '#fb7185' : '#eaf0f8'" style="font-size: 24px">{{ step === 2 ? 'Server offline' : 'One server' }}</text>
        <g v-for="(kind,i) in ['app','db','storage']" :key="kind" :transform="'translate(244 '+(99+69*i)+')'">
          <ScGlyph :kind="kind" :scale=".86" :state="step === 2 ? 'dim' : 'normal'" />
          <text x="43" y="7" :fill="['#a5b4fc','#f4c14a','#fb923c'][i]">{{ ['App code','Database','Photos'][i] }}</text>
        </g>
        <rect x="220" y="280" rx="4" width="202" height="8" fill="#34445a" />
        <rect class="capacity" x="220" y="280" rx="4" :width="step ? 202 : 43" height="8" fill="#fb923c" />
      </g>
    </svg>
  </div>
</template>

<style scoped>
text { font-size: 21px; font-weight: 600 }
.capacity { transition: width 1.2s ease-out }
</style>
