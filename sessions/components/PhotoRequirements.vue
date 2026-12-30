<script setup>
import Upload from '~icons/ph/upload-simple'
import Follow from '~icons/ph/user-plus'
import Like from '~icons/ph/heart'
import Feed from '~icons/ph/rows'
import Timer from '~icons/ph/timer'
import Availability from '~icons/ph/pulse'
import Protection from '~icons/ph/shield-check'

defineProps({ step: Number })

const groups = [
  {
    name: 'Functional requirements',
    question: 'What must the app do?',
    color: 'var(--sc-user)',
    items: [
      { step: 1, icon: Upload, text: 'Upload a photo' },
      { step: 2, icon: Follow, text: 'Follow other users' },
      { step: 3, icon: Like, text: 'Like a post' },
      { step: 4, icon: Feed, text: 'View the feed' },
    ],
  },
  {
    name: 'Non-functional requirements',
    question: 'How well must it work?',
    color: 'var(--sc-db)',
    items: [
      { step: 5, icon: Timer, text: 'Feed load target < 200 ms' },
      { step: 6, icon: Availability, text: 'Stay available if a server fails' },
      { step: 7, icon: Protection, text: 'Durability', detail: 'Never lose an uploaded photo' },
    ],
  },
]
</script>

<template>
  <div class="stage requirements">
    <div v-for="group in groups" :key="group.name" class="group"
      :class="{ overview: step === 0 }" :style="{ '--tone': group.color }">
      <div class="heading">
        <strong>{{ group.name }}</strong>
        <div>{{ group.question }}</div>
      </div>
      <ul>
        <li v-for="item in group.items" v-show="step >= item.step" :key="item.step"
          :aria-current="step === item.step ? 'step' : undefined"
          :class="{ quiet: step !== item.step && step < 8 }">
          <component :is="item.icon" aria-hidden="true" />
          <span v-if="item.detail" class="with-detail">
            <strong>{{ item.text }}</strong>
            <span>{{ item.detail }}</span>
          </span>
          <template v-else>{{ item.text }}</template>
        </li>
      </ul>
    </div>
    <strong v-if="step === 8" class="takeaway arrive">Requirements shape the architecture.</strong>
  </div>
</template>

<style scoped>
.stage.requirements {
  display: grid;
  grid-template-columns: 1fr 1fr;
  grid-template-rows: 274px 1fr;
  gap: 8px 48px;
  align-items: start;
}
.group { transition: transform .3s ease }
.group.overview { transform: translateY(100px) }
.heading { line-height: 1.25 }
.heading strong {
  display: block;
  color: var(--tone);
  font-size: 28px;
  margin-bottom: 4px;
}
.group ul {
  list-style: none;
  margin: 14px 0 0;
  padding: 0;
  display: grid;
  gap: 6px;
}
.group li {
  display: flex;
  align-items: center;
  gap: 12px;
  height: 43px;
  margin: 0;
  padding: 0 10px;
  font-size: 24px;
  line-height: 1.2;
  color: var(--sc-ink);
  border: 2px solid transparent;
  border-radius: 9px;
  transition: opacity .3s ease, transform .3s ease, border-color .3s ease;
}
.group li[aria-current] {
  transform: scale(1.04);
  border-color: var(--tone);
  background: #16293f;
  @starting-style {
    opacity: 0;
    transform: scale(1);
  }
}
.group li.quiet { opacity: .76 }
.group li:has(.with-detail) { height: 65px }
.with-detail { display: grid }
.with-detail span { font-size: 21px }
.group li::before { content: none }
.group svg { flex: none; color: var(--tone); font-size: 26px }
.takeaway {
  grid-column: 1 / -1;
  border-top: 1px solid #35506b;
  text-align: center;
  padding-top: 10px;
  font-size: 26px;
}
</style>
