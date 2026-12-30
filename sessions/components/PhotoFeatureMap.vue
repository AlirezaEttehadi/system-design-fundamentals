<script setup>
import Upload from '~icons/ph/upload-simple'
import Follow from '~icons/ph/user-plus'
import Like from '~icons/ph/heart'
import Feed from '~icons/ph/rows'

defineProps({ step: Number })

const features = [
  { icon: Upload, name: 'Upload a photo', endpoint: 'POST /photos', parts: ['app', 'db', 'storage'] },
  { icon: Follow, name: 'Follow other users', endpoint: 'POST /follows', parts: ['app', 'db'] },
  { icon: Like, name: 'Like a post', endpoint: 'POST /likes', parts: ['app', 'db'] },
  { icon: Feed, name: 'View the feed', endpoint: 'GET /feed', parts: ['app', 'db', 'cache'] },
]
const labels = {
  app: 'App server',
  db: 'Database',
  storage: 'Object storage',
  cache: 'Optional cache',
}
</script>

<template>
  <div class="stage feature-map">
    <div role="table" aria-label="Photo app features, API endpoints and components">
      <div role="row" class="columns headings">
        <div role="columnheader">
          Feature
          <svg width="66" height="22" aria-hidden="true">
            <ScArrow :points="[[2,11],[64,11]]" color="#7dd3fc" />
          </svg>
        </div>
        <div role="columnheader">
          API endpoint
          <svg width="42" height="22" aria-hidden="true">
            <ScArrow :points="[[2,11],[40,11]]" color="#5eead4" />
          </svg>
        </div>
        <div role="columnheader">Components involved</div>
      </div>
      <div v-for="(feature, i) in features" :key="feature.endpoint" role="row" class="columns mapping"
        :aria-current="step === i + 1 || (step === 5 && i === 3) ? 'step' : undefined">
        <div role="rowheader">
          <component :is="feature.icon" aria-hidden="true" />
          {{ feature.name }}
        </div>
        <div role="cell">
          <span v-if="step > i" class="endpoint sc-mono accent">{{ feature.endpoint }}</span>
        </div>
        <div role="cell">
          <div v-if="step > i" class="parts">
            <span v-for="kind in feature.parts" :key="kind" class="part"
              :class="{ selected: kind === 'cache' && step === 5 }"
              :style="{ color: 'var(--sc-' + kind + ')' }">
              <svg width="30" height="30" viewBox="0 0 64 64" aria-hidden="true">
                <ScGlyph :kind="kind" :x="32" :y="32" />
              </svg>
              {{ labels[kind] }}
            </span>
          </div>
        </div>
      </div>
    </div>
    <div v-if="step === 5" class="reason arrive">
      <span class="highlight">Feed load target &lt; 200 ms</span>
      <svg width="64" height="24"><ScArrow :points="[[2,12],[62,12]]" color="#f4c14a" /></svg>
      <span>Faster reads</span>
      <svg width="64" height="24"><ScArrow :points="[[2,12],[62,12]]" color="#fb7185" /></svg>
      <strong style="color: var(--sc-cache)">Optional cache</strong>
    </div>
    <div v-else-if="step === 7" class="questions arrive">
      <div>How many writes<br>do we expect?</div>
      <div>Does traffic<br>spike?</div>
      <div>Which jobs can run<br>asynchronously?</div>
    </div>
    <strong v-else-if="step === 8" class="arrive takeaway">
      Understand the requirements before choosing technologies.
    </strong>
  </div>
</template>

<style scoped>
.stage.feature-map {
  display: grid;
  grid-template-columns: 1fr;
  grid-template-rows: 246px 1fr;
  gap: 8px;
}
.columns {
  display: grid;
  grid-template-columns: 228px 190px 1fr;
  align-items: center;
  padding: 0 10px;
  line-height: 1.15;
}
.headings {
  height: 38px;
  font-size: 22px;
  font-weight: 600;
}
[role="columnheader"], [role="rowheader"], .parts, .part, .reason {
  display: flex;
  align-items: center;
}
[role="columnheader"] { gap: 12px }
[role="rowheader"] { gap: 9px; font-size: 22px }
[role="rowheader"] svg { font-size: 26px; color: var(--sc-user) }
.mapping {
  height: 47px;
  margin-top: 5px;
  border-radius: 9px;
  background: #16293f;
  transition: transform .3s ease, opacity .3s ease, box-shadow .3s ease;
}
[role="table"]:has([aria-current]) .mapping:not([aria-current]) { opacity: .73 }
.mapping[aria-current] {
  transform: scale(1.02);
  box-shadow: inset 0 0 0 2px var(--sc-user);
}
.endpoint { display: block; font-size: 20px; animation: reveal .25s ease-out both }
.parts { gap: 12px; animation: reveal .3s .15s ease-out both }
.part { gap: 5px; font-size: 19px; white-space: nowrap }
.selected { font-weight: 700; text-decoration: underline; text-underline-offset: 4px }
@keyframes reveal {
  from { opacity: 0; transform: translateX(-6px) }
  to { opacity: 1; transform: translateX(0) }
}
.reason { gap: 20px; justify-content: center; font-size: 24px }
.questions {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  text-align: center;
  color: var(--sc-db);
  font-size: 22px;
  line-height: 1.25;
}
.questions div + div { border-left: 1px solid #35506b }
.takeaway { text-align: center; color: var(--sc-db); font-size: 26px }
</style>
