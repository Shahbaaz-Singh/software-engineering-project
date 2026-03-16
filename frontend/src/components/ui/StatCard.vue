<script setup>
import Card from './Card.vue';

defineProps({
  label: String,
  value: [String, Number],
  trend: String,
  trendType: {
    type: String,
    default: 'neutral',
    validator: (v) => ['up', 'down', 'neutral'].includes(v)
  },
  icon: Object // Expecting a Lucide icon component
});
</script>

<template>
  <Card class="hover:border-[var(--accent-color)]/50 transition-all duration-500 group overflow-hidden relative">
    <div class="flex items-start justify-between relative z-10">
      <div>
        <p class="text-xs font-bold uppercase tracking-wider text-[var(--text-muted)] mb-1 transition-colors">{{ label }}</p>
        <h3 class="text-3xl font-black text-[var(--text-main)] transition-colors tracking-tight">{{ value }}</h3>
        
        <div v-if="trend" class="mt-3 flex items-center gap-1.5">
          <span 
            class="text-[10px] font-black px-2 py-0.5 rounded-full uppercase tracking-tighter"
            :class="{
              'bg-emerald-500/10 text-emerald-500': trendType === 'up',
              'bg-rose-500/10 text-rose-500': trendType === 'down',
              'bg-[var(--bg-main)] text-[var(--text-muted)]': trendType === 'neutral',
            }"
          >
            {{ trend }}
          </span>
          <span class="text-[10px] uppercase font-bold text-[var(--text-muted)] opacity-60">vs last month</span>
        </div>
      </div>
      
      <div v-if="icon" class="h-12 w-12 rounded-2xl bg-[var(--accent-color)]/10 flex items-center justify-center text-[var(--accent-color)] group-hover:scale-110 group-hover:bg-[var(--accent-color)] group-hover:text-white transition-all duration-500">
        <component :is="icon" class="h-6 w-6" />
      </div>
    </div>
    
    <!-- Subtle background pattern or glow -->
    <div class="absolute -right-4 -bottom-4 h-24 w-24 bg-[var(--accent-color)]/5 rounded-full blur-2xl group-hover:bg-[var(--accent-color)]/10 transition-colors duration-500"></div>
  </Card>
</template>
