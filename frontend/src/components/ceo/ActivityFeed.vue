<script setup>
import { 
  PlusCircle, 
  CheckCircle2, 
  UserPlus, 
  TrendingUp, 
  Clock 
} from 'lucide-vue-next';

const props = defineProps({
  activities: {
    type: Array,
    default: () => []
  }
});

const icons = {
  PlusCircle,
  CheckCircle2,
  UserPlus,
  TrendingUp,
  Clock
};
</script>

<template>
  <div class="p-6 bg-[var(--bg-card)] rounded-3xl shadow-lg border border-[var(--border-color)] h-full flex flex-col transition-colors duration-300">
    <div class="mb-6 flex items-center justify-between">
      <div>
        <h3 class="text-lg font-bold text-[var(--text-main)] transition-colors">Recent Activity</h3>
        <p class="text-sm text-[var(--text-muted)] transition-colors">Major company events and milestones</p>
      </div>
      <Clock class="w-5 h-5 text-[var(--text-muted)] opacity-50 transition-colors" />
    </div>
    
    <div class="flex-1 overflow-y-auto pr-2 space-y-6">
      <div v-for="activity in activities" :key="activity.id" class="relative pl-8 pb-2">
        <!-- Connecting Line -->
        <div v-if="activity.id !== activities[activities.length - 1].id" class="absolute left-4 top-10 bottom-0 w-[1px] bg-slate-100 dark:bg-slate-800 ml-[-0.5px]"></div>
        
        <div class="absolute left-0 top-0 w-8 h-8 rounded-full flex items-center justify-center transition-transform hover:scale-110" :class="activity.color">
          <component :is="icons[activity.iconName] || Clock" class="w-4 h-4" />
        </div>
        
        <div>
          <div class="flex items-center justify-between mb-1 text-[var(--text-main)] transition-colors">
            <h4 class="text-sm font-bold">{{ activity.title }}</h4>
            <span class="text-[10px] font-medium text-[var(--text-muted)] opacity-70 uppercase tracking-wider">{{ activity.timestamp }}</span>
          </div>
          <p class="text-xs text-[var(--text-muted)] leading-relaxed transition-colors">{{ activity.description }}</p>
        </div>
      </div>
    </div>
    
    <button class="mt-6 w-full py-3 bg-[var(--accent-color)]/5 border border-[var(--accent-color)]/10 text-xs font-bold text-[var(--accent-color)] rounded-2xl hover:bg-[var(--accent-color)]/20 hover:scale-[1.01] transition-all duration-300">
      View All Activities
    </button>
  </div>
</template>

<style scoped>
::-webkit-scrollbar {
  width: 4px;
}
::-webkit-scrollbar-track {
  background: transparent;
}
::-webkit-scrollbar-thumb {
  background: #e2e8f0;
  border-radius: 10px;
}
.dark ::-webkit-scrollbar-thumb {
  background: #1e293b;
}
</style>
