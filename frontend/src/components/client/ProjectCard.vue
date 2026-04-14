<script setup>
import { 
  Calendar, 
  ChevronRight, 
  Clock, 
  LayoutDashboard 
} from 'lucide-vue-next';
import { Card, Badge } from '../ui';
import ProgressBar from './ProgressBar.vue';

defineProps({
  project: {
    type: Object,
    required: true
  }
});

// CHANGED: handle backend status values (Todo, InProgress, Completed, Blocked) alongside old ones
const getStatusColor = (status) => {
  switch (status.toLowerCase()) {
    case 'ongoing':
    case 'inprogress':
      return 'bg-blue-500/10 text-blue-400 border-blue-500/20';
    case 'completed':
    case 'done':
      return 'bg-[#5DEE92]/10 text-[#5DEE92] border-[#5DEE92]/20';
    case 'pending':
    case 'todo':
    case 'review':
      return 'bg-amber-500/10 text-amber-400 border-amber-500/20';
    case 'Blocked':
      return 'bg-red-500/10 text-red-400 border-red-500/20';
    default:
      return 'bg-slate-500/10 text-slate-400 border-slate-500/20';
  }
};
</script>

<template>
  <Card class="hover:border-[var(--accent-color)]/50 transition-all duration-300 group cursor-pointer relative overflow-hidden">
    <!-- Subtle Gradient Glow -->
    <div class="absolute -right-10 -top-10 h-32 w-32 bg-[var(--accent-color)] opacity-5 blur-[60px] group-hover:opacity-15 transition-opacity"></div>
    
    <router-link :to="`/client/projects/${project.project_id}`" class="block p-7">
      <div class="flex items-start justify-between mb-6">
        <div class="h-14 w-14 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)] flex items-center justify-center text-[var(--accent-color)] group-hover:scale-110 transition-transform shadow-lg">
          <LayoutDashboard class="h-7 w-7" />
        </div>
        <Badge :class="[getStatusColor(project.status), 'px-4 py-1.5 font-black uppercase text-[10px] tracking-widest border border-solid rounded-xl shadow-sm']">
          {{ project.status }}
        </Badge>
      </div>

      <div class="space-y-2 mb-8">
        <h3 class="text-xl font-black text-[var(--text-main)] tracking-tight group-hover:text-[var(--accent-color)] transition-colors line-clamp-1">
          {{ project.title }}
        </h3>
        <p class="text-xs text-[var(--text-muted)] font-medium line-clamp-2 leading-relaxed opacity-80 uppercase tracking-wider">
          {{ project.description }}
        </p>
      </div>

      <div class="space-y-5">
        <ProgressBar :progress="project.progress" show-label />

        <div class="flex items-center justify-between pt-4 border-t border-[var(--border-color)]/40">
          <div class="flex items-center gap-4">
            <div class="flex items-center gap-2 text-[var(--text-muted)]">
              <Calendar class="h-4 w-4" />
              <span class="text-[11px] font-bold uppercase tracking-wider">
                {{ project.deadline ? new Date(project.deadline).toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' }) : 'No Deadline' }}
              </span>
            </div>
          </div>
          <div class="flex items-center gap-1 text-[var(--accent-color)] font-black text-[10px] uppercase tracking-widest opacity-0 group-hover:opacity-100 transition-all transform translate-x-2 group-hover:translate-x-0">
            View Project
            <ChevronRight class="h-4 w-4" />
          </div>
        </div>
      </div>
    </router-link>
  </Card>
</template>