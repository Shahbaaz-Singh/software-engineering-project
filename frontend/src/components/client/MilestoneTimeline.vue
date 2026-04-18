<script setup>
import { Check, Clock, AlertCircle } from 'lucide-vue-next';

defineProps({
  milestones: {
    type: Array,
    required: true
  }
});
</script>

<template>
  <div class="space-y-12 relative py-4">
    <!-- Animated Timeline Line -->
    <div class="absolute left-6 top-0 bottom-0 w-[3px] bg-gradient-to-b from-[#5DEE92]/30 via-[var(--border-color)] to-[var(--border-color)] rounded-full"></div>
    
    <div v-for="(milestone, index) in milestones" :key="index" class="relative pl-16 group">
      <!-- Milestone Indicator -->
      <div 
        class="absolute left-3 top-0 h-7 w-7 rounded-full flex items-center justify-center border-2 z-10 transition-all duration-300 shadow-[0_0_12px_rgba(0,0,0,0.5)] transform -translate-x-1/2 group-hover:scale-125"
        :class="[
          milestone.status === 'completed' 
            ? 'bg-[#5DEE92] border-[#5DEE92] text-black shadow-[0_0_15px_#5DEE92]' 
            : 'bg-[var(--bg-card)] border-[var(--border-color)] text-[var(--accent-color)]'
        ]"
      >
        <Check v-if="milestone.status === 'completed'" class="h-4 w-4 stroke-[3]" />
        <Clock v-else class="h-4 w-4" />
      </div>

      <div class="space-y-3 bg-[var(--bg-main)]/30 p-6 rounded-[1.5rem] border border-[var(--border-color)]/40 hover:border-[var(--accent-color)]/30 transition-all hover:bg-[var(--bg-main)]/50">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div class="space-y-1">
            <h4 class="font-black text-sm uppercase tracking-widest leading-tight" :class="milestone.status === 'completed' ? 'text-[var(--accent-color)]' : 'text-[var(--text-main)]'">
              {{ milestone.title }}
            </h4>
            <p class="text-[11px] font-bold text-[var(--text-muted)] uppercase tracking-wider italic">
              Expected Date: {{ milestone.date }}
            </p>
          </div>
          <span 
            class="px-3 py-1 rounded-full text-[9px] font-black uppercase tracking-widest border border-solid self-start md:self-center"
            :class="[
              milestone.status === 'completed' || milestone.status === 'done' || milestone.status === 'complete'
                ? 'bg-[#5DEE92]/10 text-[#5DEE92] border-[#5DEE92]/20' 
                : milestone.status === 'inprogress'
                ? 'bg-blue-500/10 text-blue-400 border-blue-500/20'
                : 'bg-amber-500/10 text-amber-400 border-amber-500/20'
            ]"
          >
            {{ milestone.status }}
          </span>
        </div>
        <p class="text-xs text-[var(--text-muted)] font-medium leading-relaxed max-w-2xl opacity-80 letter-spacing-wide">
          {{ milestone.description }}
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.letter-spacing-wide {
  letter-spacing: 0.01em;
}
</style>
