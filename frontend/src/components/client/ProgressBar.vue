<script setup>
defineProps({
  progress: {
    type: Number,
    required: true
  },
  height: {
    type: String,
    default: 'h-2'
  },
  showLabel: {
    type: Boolean,
    default: false
  }
});
</script>

<template>
  <div class="w-full">
    <div v-if="showLabel" class="flex justify-between items-center mb-2">
      <span class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider text-green-400">Progress</span>
      <span class="text-xs font-black text-[var(--text-main)]">{{ progress }}%</span>
    </div>
    <div :class="['w-full bg-[var(--bg-main)] rounded-full overflow-hidden border border-[var(--border-color)]', height]">
      <div 
        class="h-full bg-gradient-to-r from-[var(--accent-color)] to-[#4ade80] rounded-full transition-all duration-500 ease-out shadow-[0_0_12px_rgba(93,238,146,0.3)]"
        :style="{ width: `${progress}%` }"
      ></div>
    </div>
  </div>
</template>
