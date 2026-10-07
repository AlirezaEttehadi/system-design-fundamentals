<script setup>
defineProps({
  label: String,
  value: String,
  tone: {
    type: String,
    default: 'gold',
  },
})
</script>

<template>
  <div class="panel" :class="tone === 'teal' ? 'panel-teal' : tone === 'rose' ? 'panel-rose' : 'panel-gold'">
    <div class="text-xs tracking-widest uppercase op-80">{{ label }}</div>
    <div class="mt-1 text-xl font-semibold leading-snug">{{ value }}</div>
    <div v-if="$slots.default" class="mt-2 text-sm op-90">
      <slot />
    </div>
  </div>
</template>
