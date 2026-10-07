<script setup>
import { computed } from 'vue'
import { useNav } from '@slidev/client'

const { currentPage, currentLayout } = useNav()
const hidden = computed(() =>
  ['cover', 'intro', 'end', 'section', 'statement', 'quote', 'fact'].includes(currentLayout.value),
)
</script>

<template>
  <footer v-if="!hidden && currentPage > 1" class="deck-footer">
    <span>Caches</span>
    <span style="flex:1" />
    <span><SlideCurrentNo /> / <SlidesTotal /></span>
  </footer>
</template>
