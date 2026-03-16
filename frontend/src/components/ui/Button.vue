<script setup>
import { computed } from 'vue';
import { clsx } from 'clsx';
import { twMerge } from 'tailwind-merge';

const props = defineProps({
  variant: {
    type: String,
    default: 'primary',
    validator: (v) => ['primary', 'secondary', 'outline', 'ghost', 'danger'].includes(v)
  },
  size: {
    type: String,
    default: 'md',
    validator: (v) => ['sm', 'md', 'lg', 'icon'].includes(v)
  },
  class: String
});

const classes = computed(() => {
  const base = 'inline-flex items-center justify-center rounded-lg font-medium transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2 disabled:opacity-50 disabled:pointer-events-none active:scale-95';
  
  const variants = {
    primary: 'bg-[var(--accent-color)] text-white hover:opacity-90 focus:ring-[var(--accent-color)] shadow-sm',
    secondary: 'bg-[var(--border-color)] text-[var(--text-main)] hover:opacity-80 focus:ring-[var(--text-muted)]',
    outline: 'border border-[var(--border-color)] bg-transparent text-[var(--text-main)] hover:bg-[var(--border-color)] focus:ring-[var(--text-muted)]',
    ghost: 'text-[var(--text-muted)] hover:bg-[var(--border-color)] hover:text-[var(--text-main)]',
    danger: 'bg-red-500 text-white hover:bg-red-600 focus:ring-red-400'
  };

  const sizes = {
    sm: 'px-3 py-1.5 text-xs',
    md: 'px-4 py-2 text-sm',
    lg: 'px-6 py-3 text-base',
    icon: 'h-9 w-9 p-0'
  };

  return twMerge(clsx(base, variants[props.variant], sizes[props.size], props.class));
});
</script>

<template>
  <button :class="classes">
    <slot />
  </button>
</template>
