<script setup>
defineProps({
  name: String,
  where: String,
})
</script>

<template>
  <div class="panel h-full">
    <div class="kicker mb-2">{{ where }}</div>
    <div class="text-lg font-semibold leading-tight">{{ name }}</div>
    <div class="mt-2 text-sm muted leading-snug">
      <slot />
    </div>
  </div>
</template>
