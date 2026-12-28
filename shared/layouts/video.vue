<script setup>
import '../styles/video.css'
</script>

<template>
  <div class="slidev-layout sc video" :class="{ 'video-studio': $route.query.studio !== undefined }">
    <div v-if="$frontmatter.section" class="chapter">{{ $frontmatter.section }}</div>
    <slot />
  </div>
</template>
