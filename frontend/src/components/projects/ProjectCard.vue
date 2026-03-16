<script setup>
import { 
  MoreHorizontal, 
  Calendar, 
  Users, 
  Target,
  ArrowUpRight,
  Clock
} from 'lucide-vue-next';
import { Card, Badge, Avatar } from '../ui';

const props = defineProps({
  project: {
    type: Object,
    required: true
  }
});

const getStatusVariant = (status) => {
  switch (status.toLowerCase()) {
    case 'in progress': return 'info';
    case 'on hold': return 'warning';
    case 'completed': return 'success';
    case 'delayed': return 'danger';
    default: return 'default';
  }
};

const getProgressColor = (progress) => {
  if (progress >= 80) return 'bg-[var(--accent-color)]';
  if (progress >= 40) return 'bg-emerald-400';
  return 'bg-emerald-200';
};
</script>

<template>
  <div class="group relative h-full">
    <!-- Animated Glow Effect -->
    <div 
      class="absolute -inset-0.5 bg-gradient-to-r from-[var(--accent-color)] to-emerald-400 rounded-[2rem] opacity-0 group-hover:opacity-10 transition duration-500 blur-md"
    ></div>
    
    <router-link :to="`/projects/${project.id}`" class="h-full relative overflow-hidden transition-all duration-500 group-hover:-translate-y-2 hover:shadow-2xl hover:shadow-[var(--accent-color)]/5 flex flex-col border border-[var(--border-color)] hover:border-[var(--accent-color)]/30 cursor-pointer">
      <div class="p-6 flex-1 flex flex-col">
        <!-- Top Section -->
        <div class="flex items-center justify-between mb-6">
          <Badge :variant="getStatusVariant(project.status)" class="capitalize px-3 py-1 text-[10px] font-black tracking-widest flex items-center gap-1.5">
            <span class="h-1.5 w-1.5 rounded-full bg-current animate-pulse"></span>
            {{ project.status }}
          </Badge>
          <button @click.prevent class="p-2 rounded-xl bg-[var(--bg-main)]/50 text-[var(--text-muted)] hover:text-[var(--text-main)] hover:bg-[var(--bg-main)] transition-all">
            <MoreHorizontal class="h-4 w-4" />
          </button>
        </div>

        <!-- Project Title & Details -->
        <div class="mb-6">
          <h3 class="text-xl font-black text-[var(--text-main)] group-hover:text-[var(--accent-color)] transition-colors tracking-tight mb-2">
            {{ project.name }}
          </h3>
          <p class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest opacity-70">
            {{ project.client }}
          </p>
        </div>

        <!-- Progress Section -->
        <div class="mb-8 space-y-3">
          <div class="flex items-center justify-between text-xs mb-1">
            <span class="font-bold text-[var(--text-muted)] uppercase tracking-tighter">Completion</span>
            <span class="font-black text-[var(--text-main)]">{{ project.progress }}%</span>
          </div>
          <div class="h-3 w-full bg-[var(--bg-main)] rounded-full overflow-hidden p-0.5 border border-[var(--border-color)]/50">
            <div 
              class="h-full rounded-full transition-all duration-1000 ease-out relative overflow-hidden"
              :class="getProgressColor(project.progress)"
              :style="{ width: `${project.progress}%` }"
            >
              <!-- Shimmer animation for progress -->
              <div class="absolute inset-0 bg-white/20 -translate-x-full animate-[shimmer_2s_infinite]"></div>
            </div>
          </div>
        </div>

        <!-- Team & Deadline Footer -->
        <div class="mt-auto pt-6 border-t border-[var(--border-color)]/50 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="flex -space-x-3">
              <Avatar 
                v-for="member in project.team.slice(0, 3)" 
                :key="member" 
                :name="member" 
                size="xs" 
                class="ring-2 ring-[var(--bg-card)] ring-inset transition-transform group-hover:translate-x-1"
              />
              <div v-if="project.team.length > 3" class="h-7 w-7 rounded-full bg-[var(--bg-main)] border-2 border-[var(--bg-card)] flex items-center justify-center text-[10px] font-black text-[var(--text-muted)]">
                +{{ project.team.length - 3 }}
              </div>
            </div>
            <span class="text-[10px] uppercase font-black text-[var(--text-muted)] tracking-tighter">Squad</span>
          </div>

          <div class="flex items-center gap-2 text-[var(--text-muted)] bg-[var(--bg-main)] px-3 py-1.5 rounded-full border border-[var(--border-color)] group-hover:bg-[var(--accent-color)]/5 group-hover:border-[var(--accent-color)]/20 transition-colors">
            <Clock class="h-3 w-3" />
            <span class="text-[10px] font-black uppercase tracking-widest">{{ project.deadline }}</span>
          </div>
        </div>
      </div>

      <!-- Bottom Decorative Bar -->
      <div 
        class="h-1.5 w-full bg-gradient-to-r transition-all duration-500 scale-x-0 group-hover:scale-x-100 origin-left"
        :class="[
          project.status === 'Delayed' ? 'from-rose-500 to-orange-500' : 
          'from-[var(--accent-color)] to-emerald-400'
        ]"
      ></div>
    </router-link>

    <!-- Floating Arrow on Hover -->
    <div class="absolute -top-3 -right-3 opacity-0 group-hover:opacity-100 transition-all duration-500 translate-y-2 group-hover:translate-y-0">
       <div class="bg-[var(--accent-color)] text-white p-3 rounded-2xl shadow-xl shadow-[var(--accent-color)]/30 transform transition-transform hover:scale-110 active:scale-95">
          <ArrowUpRight class="h-5 w-5" />
       </div>
    </div>
  </div>
</template>

<style scoped>
@keyframes shimmer {
  100% {
    transform: translateX(100%);
  }
}
</style>
