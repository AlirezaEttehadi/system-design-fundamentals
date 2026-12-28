<script setup>
defineProps({ step: Number, feed: Boolean })
const uploadSteps = [
  'The client requests an upload.',
  'The app saves the owner, caption and timestamp.',
  'The app sends back a pre-signed upload URL.',
  'The file goes straight to object storage.',
  'Workers create thumbnails or update the feed.',
]
const feedSteps = [
  'The app checks the cache for the list of posts.',
  'Cache hit · The app returns the list without a database read.',
  'Cache miss · The app reads the posts from the database.',
  'The app returns the list and saves a copy in the cache.',
  'The client uses the image URLs to fetch the photos.',
  'The CDN fetches files from object storage when needed.',
]
</script>

<template>
  <div class="stage stack" style="gap: 8px">
    <svg viewBox="0 0 880 270" width="880" role="img" :aria-label="feed ? feedSteps[step] : uploadSteps[step]">
      <g class="camera" :class="{ request: !feed && step === 0, detail: feed ? step < 2 : step === 1 || step === 2 }">
        <g class="focusable" :class="{ quiet: feed ? step === 2 : step === 1 || step === 4 }">
          <ScGlyph kind="user" :x="53" :y="88" label="Client" label-pos="above" :label-size="20" />
        </g>
        <g class="focusable" :class="{ quiet: feed ? step >= 4 : step === 3 }">
          <ScGlyph kind="app" :x="396" :y="88" label="App server" label-pos="above" :label-size="20" />
        </g>
        <template v-if="!feed">
          <g class="focusable" :class="{ quiet: step > 0 }">
            <ScGlyph kind="lb" :x="225" :y="88" label="Load balancer" label-pos="above" :label-size="20" />
            <ScArrow :points="[[87,88],[190,88]]" color="#7dd3fc" :flow="step === 0" />
            <ScArrow :points="[[259,88],[361,88]]" color="#5eead4" :flow="step === 0" />
          </g>
          <g v-if="step >= 1" class="focusable" :class="{ quiet: step !== 1 }">
            <ScArrow :points="[[431,88],[585,88]]" color="#f4c14a" label="Metadata" :label-size="19" :ly="-16" :flow="step === 1" />
            <ScGlyph kind="db" :x="620" :y="88" label="Database" label-pos="above" :label-size="20" />
          </g>
          <g v-if="step >= 2" class="focusable" :class="{ quiet: step !== 2 }">
            <ScArrow :points="[[396,122],[396,147],[53,147],[53,122]]" color="#a5b4fc" :flow="step === 2" label="Pre-signed URL" :label-size="19" />
          </g>
          <g v-if="step >= 3" class="focusable" :class="{ quiet: step !== 3 }">
            <ScArrow :points="[[24,122],[24,215],[312,215]]" color="#fb923c" :width="3.5" :flow="step === 3" label="Image bytes" :ly="-14" :label-size="20" />
            <ScGlyph kind="storage" :x="347" :y="215" label="Object storage" :label-size="20" />
          </g>
          <g v-if="step === 4" class="arrive">
            <ScArrow :points="[[430,110],[542,215],[585,215]]" color="#d8b4fe" flow />
            <ScGlyph kind="queue" :x="620" :y="215" label="Message queue" :label-size="20" />
            <ScArrow :points="[[655,215],[761,215]]" color="#34d399" flow />
            <ScGlyph kind="worker" :x="796" :y="215" label="Worker" :label-size="20" />
          </g>
        </template>
        <template v-else>
          <g class="focusable" :class="{ quiet: step >= 4 }">
            <ScArrow v-if="step === 0 || step === 2" :points="[[87,88],[361,88]]" color="#7dd3fc" label="GET /feed" :label-size="20" :ly="-16" :flow="step === 0" />
            <ScArrow v-else :points="[[361,88],[87,88]]" color="#7dd3fc" label="Posts + image URLs" :label-size="20" :ly="-16" :flow="step < 4" />
            <ScGlyph kind="cache" :x="620" :y="88" label="Cache" label-pos="above" :label-size="20" />
            <ScArrow v-if="step === 0 || step === 3" :points="[[431,88],[585,88]]" color="#fb7185" :label="step === 0 ? 'Lookup' : 'Save posts'" :label-size="19" :ly="-16" flow />
            <ScArrow v-if="step === 1 || step === 2" :points="[[585,88],[431,88]]" color="#fb7185" :label="step === 1 ? 'Hit' : 'Miss'" :label-size="19" :ly="-16" flow />
            <g v-if="step === 2 || step === 3">
              <ScGlyph kind="db" :x="796" :y="88" label="Database" label-pos="above" :label-size="20" />
              <ScArrow v-if="step === 2" :points="[[396,122],[396,161],[796,161],[796,122]]" color="#f4c14a" label="Read posts" :label-size="19" flow />
              <ScArrow v-else :points="[[796,122],[796,161],[396,161],[396,122]]" color="#f4c14a" label="Post data" :label-size="19" flow />
            </g>
          </g>
          <g v-if="step >= 4" class="arrive">
            <rect x="352" y="185" width="88" height="56" rx="12" stroke="#5eead4" fill="#102f39" stroke-width="2" />
            <text x="396" y="221" text-anchor="middle" fill="#5eead4" style="font-size: 22px; font-weight: 700">CDN</text>
            <ScArrow :points="[[42,122],[42,199],[346,199]]" color="#7dd3fc" label="Request images" :label-size="19" :flow="step === 4" />
            <ScArrow :points="[[346,229],[11,229],[11,114],[20,114]]" color="#5eead4" label="Photos" :ly="24" :label-size="19" flow />
            <g v-if="step === 5">
              <ScArrow :points="[[446,199],[760,199]]" color="#5eead4" label="Fetch if needed" :label-size="19" flow />
              <ScArrow :points="[[760,229],[446,229]]" color="#fb923c" label="Image files" :ly="24" :label-size="19" flow />
              <ScGlyph kind="storage" :x="796" :y="213" label="Object storage" :label-size="20" />
            </g>
          </g>
        </template>
      </g>
    </svg>
    <div :key="step" class="arrive" style="font-size: 24px">
      <span class="highlight" style="margin-right: 14px; font-weight: 600">0{{ step + 1 }}</span>
      {{ (feed ? feedSteps : uploadSteps)[step] }}
    </div>
  </div>
</template>

<style scoped>
.camera { transition: transform .38s ease-in-out }
.request { transform: translate(101px, 30px) scale(1.48) }
.detail { transform: translate(42px, 35px) scale(1.18) }
</style>
