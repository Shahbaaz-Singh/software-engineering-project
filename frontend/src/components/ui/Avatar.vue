<script setup>
import { computed } from 'vue';
import { clsx } from 'clsx';
import { twMerge } from 'tailwind-merge';

const props = defineProps({
  src: String,
  alt: String,
  name: String,
  size: {
    type: String,
    default: 'md',
    validator: (v) => ['sm', 'md', 'lg'].includes(v)
  },
  class: String
});

const initials = computed(() => {
  if (!props.name) return '';
  return props.name
    .split(' ')
    .map(n => n[0])
    .join('')
    .toUpperCase()
    .slice(0, 2);
});

const classes = computed(() => {
  const base = 'relative flex items-center justify-center rounded-full overflow-hidden bg-[var(--accent-color)]/10 text-[var(--accent-color)] font-semibold uppercase shrink-0 transition-colors duration-300';
  
  const sizes = {
    sm: 'h-8 w-8 text-[10px]',
    md: 'h-10 w-10 text-xs',
    lg: 'h-12 w-12 text-sm'
  };

  return twMerge(clsx(base, sizes[props.size], props.class));
});
</script>

<template>
  <div :class="classes">
    <img v-if="src" :src="src" :alt="alt || name" class="h-full w-full object-cover" />
    <span v-else>{{ initials }}</span>
  </div>
</template>
