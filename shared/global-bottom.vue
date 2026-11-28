<script setup>
import { computed } from 'vue'
import { useNav } from '@slidev/client'

const { currentPage, currentLayout, currentSlideRoute } = useNav()
const hidden = computed(() =>
  ['cover', 'intro', 'end', 'section', 'statement', 'quote', 'fact'].includes(currentLayout.value),
)
// Optional per-slide section marker: set `section: Name` in a slide's frontmatter.
const section = computed(() => currentSlideRoute.value?.meta?.slide?.frontmatter?.section)
</script>

<template>
  <footer v-if="!hidden && currentPage > 1" class="deck-footer">
    <span>{{ $slidev.configs.title }}</span>
    <span v-if="section" class="sec">{{ section }}</span>
    <span style="flex:1" />
    <span><SlideCurrentNo /> / <SlidesTotal /></span>
  </footer>
</template>
