<script setup>
import { computed } from 'vue';
import { StatCard } from '@/components/ui';

defineProps({
  label: String,
  value: [String, Number],
  trend: String,
  trendType: {
    type: String,
    default: 'neutral',
    validator: (v) => ['up', 'down', 'neutral'].includes(v)
  },
  icon: Object
});
</script>

<template>
  <StatCard
    :label="label"
    :value="value"
    :trend="trend"
    :trendType="trendType"
    :icon="icon"
    class="!rounded-2xl border-none shadow-lg shadow-black/[0.03] bg-[var(--bg-card)] text-[var(--text-main)] overflow-hidden"
  >
    <!-- Custom styling for CEO metrics if needed -->
  </StatCard>
</template>

<style scoped>
@reference "tailwindcss";

:deep(.h-12.w-12) {
  @apply rounded-xl;
}
</style>
