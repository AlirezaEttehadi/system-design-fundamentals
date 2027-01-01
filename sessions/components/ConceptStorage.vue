<script setup>
defineProps({ topic: String, step: Number })

const cache = [
  ['Check cache', 'The app looks for a copy in fast memory first.'],
  ['Read on miss', 'If the cache has no copy, the app reads from the database.'],
  ['Return data', 'The database returns the requested data to the app.'],
  ['Save copy', 'The app stores the result in the cache for the next read.'],
]
</script>

<template>
  <div v-if="topic === 'rows'" class="scene">
    <div class="pair">
      <div :class="step < 3 || step === 5 ? 'active' : 'soft'">
        <strong class="feature">Indexing</strong>
        <div>Find a row without a full scan</div>
        <svg viewBox="0 0 410 123">
          <text x="205" y="22">{{ step ? 'B-tree index' : 'Full table scan' }}</text>
          <path v-if="step" d="M205 32 L67 78 M205 32 L343 78" stroke="#627f9f" stroke-width="2" />
          <path v-if="step" d="M205 32 V78" stroke="#34d399" stroke-width="4" />
          <g v-for="(range, i) in ['1–100', '101–200', '201–300']" :key="range" :transform="'translate('+ (i*138) +' 80)'">
            <rect width="134" height="41" rx="6" :fill="step && i === 1 ? '#13463e' : '#1a3046'" />
            <text x="67" y="28">{{ step && i === 1 ? 'Row 142' : range }}</text>
          </g>
        </svg>
        <div class="note">{{ step < 2 ? 'Look up row 142' : 'Faster reads, extra space and slower writes' }}</div>
      </div>
      <div :class="step >= 3 ? 'active' : 'soft'">
        <strong class="feature">Vertical partitioning</strong>
        <div>Split columns by usage</div>
        <svg viewBox="0 0 410 123">
          <text x="205" y="22">Wide users table</text>
          <path d="M205 32 V54 M67 77 V54 H343 V77 M205 54 V77" stroke="#5eead4" stroke-width="2" fill="none" />
          <g v-for="(part, i) in ['Profile', 'Auth', 'Billing']" :key="part" :transform="'translate('+ (i*138) +' 80)'">
            <rect width="134" height="41" rx="6" fill="#13383c" />
            <text x="67" y="28">{{ part }}</text>
          </g>
        </svg>
        <div class="note">{{ step === 4 || step === 5 ? 'Faster queries and better isolation for sensitive data' : 'Group columns that belong together' }}</div>
      </div>
    </div>
  </div>

  <div v-else-if="topic === 'cache'" class="scene">
    <div class="explain"><strong>Cache-aside</strong> keeps a copy of frequently read data in memory.</div>
    <svg viewBox="0 0 880 153">
      <ScGlyph kind="cache" :x="80" :y="71" label="Cache" :label-size="22" />
      <ScGlyph kind="app" :x="440" :y="71" label="App" :label-size="22" />
      <ScGlyph kind="db" :x="800" :y="71" label="Database" :label-size="22" />
      <g v-if="step < 4" :key="step">
        <PhotoFlow :points="step === 1 || step === 2 ? [[478,71],[762,71]] : [[402,71],[118,71]]"
          :reverse="step === 2" :phase="0" :hops="1" :color="['#fb7185','#f4c14a','#5eead4','#fb7185'][step]" />
        <text :x="step === 1 || step === 2 ? 620 : 260" y="53">{{ cache[step][0] }}</text>
        <text v-if="step === 1" x="80" y="21" class="miss">Miss</text>
      </g>
      <g v-else>
        <text x="260" y="79">Time to live (TTL)</text>
        <text x="620" y="62">Write-through</text>
        <text x="620" y="94">Write-behind</text>
      </g>
    </svg>
    <div class="cue">{{ step === 4 ? 'Invalidation and write policies affect how fresh the cached copy is.' : cache[step][1] }}</div>
  </div>

  <div v-else-if="topic === 'blob'" class="scene">
    <div class="explain"><strong>Blob storage</strong> keeps large files as objects.</div>
    <svg viewBox="0 0 880 148">
      <ScGlyph kind="db" :x="158" :y="64" label="Database" :label-size="22" />
      <ScGlyph kind="storage" :x="722" :y="64" label="Object store" :label-size="22" />
      <ScArrow :x1="196" :x2="684" :y1="64" :y2="64" dashed color="#fb923c" label="URL points to file" :label-size="22" />
    </svg>
    <div class="cue">Photos, videos and documents live outside the database.</div>
  </div>

  <div v-else class="scene">
    <div class="pair">
      <div class="active">
        <strong class="feature">Denormalization</strong>
        <div>Copy fields to avoid costly joins</div>
        <div class="copies">
          <div v-for="n in 2" :key="n"><span>Copied field</span></div>
        </div>
        <div class="note">{{ step ? 'More storage and more copies to update' : 'Useful when reads far outnumber writes' }}</div>
      </div>
      <div :class="step < 2 ? 'soft' : 'active'">
        <strong class="feature">Blob storage</strong>
        <div>Store large files as objects</div>
        <svg viewBox="0 0 410 112">
          <ScGlyph kind="db" :x="63" :y="46" label="Database" :label-size="20" />
          <ScGlyph kind="storage" :x="337" :y="46" label="Object store" :label-size="20" />
          <ScArrow :x1="98" :x2="302" :y1="46" :y2="46" dashed color="#fb923c" label="URL points to file" :label-size="19" />
        </svg>
        <div class="note">Photos, videos and documents live outside the database.</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
text { font-size: 21px; fill: #eaf0f8; text-anchor: middle }
text.miss { fill: #fb7185 }
.pair .note { min-height: 53px }
.copies { height: 112px; display: flex; align-items: center; gap: 18px }
.copies div { flex: 1; padding: 12px; border: 1px solid #53718d; border-radius: 6px }
.copies span { display: block; background: #f4c14a22; text-align: center; font-size: 21px; color: #ffdc83; padding: 5px }
</style>
