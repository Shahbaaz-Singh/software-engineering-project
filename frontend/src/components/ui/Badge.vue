<script setup>
import { computed } from 'vue';
import { clsx } from 'clsx';
import { twMerge } from 'tailwind-merge';

const props = defineProps({
  variant: {
    type: String,
    default: 'default',
    validator: (v) => ['default', 'success', 'warning', 'danger', 'info', 'review'].includes(v)
  },
  class: String
});

const classes = computed(() => {
  const base = 'inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium';
  
  const variants = {
    default: 'bg-[var(--bg-main)] text-[var(--text-muted)] border border-[var(--border-color)]',
    success: 'bg-emerald-500/10 text-emerald-500 border border-emerald-500/20',
    warning: 'bg-amber-500/10 text-amber-500 border border-amber-500/20',
    danger: 'bg-red-500/10 text-red-500 border border-red-500/20',
    info: 'bg-[var(--accent-color)]/10 text-[var(--accent-color)] border border-[var(--accent-color)]/20',
    review: 'bg-amber-500/10 text-amber-500 border border-amber-500/20'
  };

  return twMerge(clsx(base, variants[props.variant], props.class));
});
</script>

<template>
  <span :class="classes">
    <slot />
  </span>
</template>
