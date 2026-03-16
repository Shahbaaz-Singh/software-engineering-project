<script setup>
import { computed } from 'vue';
import { clsx } from 'clsx';
import { twMerge } from 'tailwind-merge';

const props = defineProps({
  class: String,
  noPadding: Boolean
});

const classes = computed(() => {
  const base = 'bg-[var(--bg-card)] rounded-xl border border-[var(--border-color)] shadow-sm overflow-hidden';
  return twMerge(clsx(base, props.class));
});
</script>

<template>
  <div :class="classes">
    <div v-if="$slots.header" class="px-6 py-4 border-b border-[var(--border-color)] bg-[var(--bg-main)]/50">
      <slot name="header" />
    </div>
    <div :class="clsx(!noPadding && 'p-6')">
      <slot />
    </div>
    <div v-if="$slots.footer" class="px-6 py-4 border-t border-[var(--border-color)] bg-[var(--bg-main)]/50">
      <slot name="footer" />
    </div>
  </div>
</template>
