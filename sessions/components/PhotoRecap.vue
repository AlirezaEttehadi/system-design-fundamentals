<script setup>
import PhotoPost from './PhotoPost.vue'

defineProps({ step: Number })
</script>

<template>
  <div class="stage recap">
    <div class="definition">
      <span v-if="step >= 2" class="arrive">Turning requirements into a system whose components work together.</span>
    </div>
    <div class="comparison">
      <div class="design focusable" :class="{ quiet: step === 1 }">
        <div class="caption">A few thousand users</div>
        <strong>One server</strong>
        <div class="machine">
          <div v-for="[kind, name] in [['app', 'App code'], ['db', 'Database'], ['photo', 'Photos']]" :key="kind">
            <PhotoPost v-if="kind === 'photo'" style="width: 52px" />
            <svg v-else width="62" height="62" viewBox="0 0 62 62">
              <ScGlyph :kind="kind" :x="31" :y="31" />
            </svg>
            {{ name }}
          </div>
        </div>
      </div>
      <svg v-if="step" class="arrive" width="54" height="36" aria-hidden="true">
        <ScArrow :points="[[2,18],[51,18]]" color="#f4c14a" :width="3" />
      </svg>
      <div v-if="step" class="design arrive">
        <div class="caption">10 million daily users</div>
        <strong class="accent">Multiple components</strong>
        <svg width="436" viewBox="0 0 436 150" role="img" aria-label="The phone sends a request to the app servers, which save photo details in the database. The phone uploads the photo directly to object storage.">
          <ScGlyph kind="user" :x="42" :y="53" :scale=".8" label="Phone" label-pos="above" :label-size="18" />
          <ScGlyph kind="app" :x="203" :y="53" :scale=".8" label="App servers" label-pos="above" :label-size="18" />
          <ScGlyph kind="db" :x="379" :y="53" :scale=".8" label="Database" label-pos="above" :label-size="18" />
          <ScArrow :points="[[69,53],[176,53]]" color="#7dd3fc" label="Request" :label-size="18" />
          <ScArrow :points="[[230,53],[352,53]]" color="#f4c14a" label="Metadata" :label-size="18" />
          <ScArrow :points="[[42,80],[42,119],[176,119]]" color="#fb923c" />
          <text x="111" y="108" style="font-size: 18px" text-anchor="middle" fill="#fb923c">Photo file</text>
          <ScGlyph kind="storage" :x="203" :y="119" :scale=".8" />
          <text x="242" y="125" style="font-size: 18px" fill="#eaf0f8">Object storage</text>
        </svg>
      </div>
    </div>
    <strong v-if="step === 3" class="highlight arrive">Let requirements guide your design decisions.</strong>
  </div>
</template>

<style scoped>
.video .stage.recap {
  top: 123px;
  display: grid;
  grid-template-rows: 44px 230px 48px;
  grid-template-columns: 1fr;
  gap: 0;
}
.definition { font-size: 25px }
.comparison {
  display: grid;
  grid-template-columns: 350px 54px 436px;
  gap: 20px;
  align-items: center;
}
.design {
  display: grid;
  grid-template-rows: 28px 40px 150px;
  text-align: center;
  justify-items: center;
  align-items: center;
}
.design strong { font-size: 28px }
.machine {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  width: 100%;
  padding: 13px 6px;
  border: 2px solid #506981;
  border-radius: 17px;
  background: #122337;
}
.machine > div {
  display: grid;
  grid-template-rows: 65px 29px;
  place-items: center;
  font-size: 18px;
  font-weight: 600;
}
.recap .highlight {
  text-align: center;
  font-size: 28px;
  border-top: 1px solid #35506b;
  padding-top: 10px;
}
</style>
