<script setup>
import { 
  Briefcase, 
  Clock, 
  MoreVertical, 
  ExternalLink,
  Zap,
  Coffee,
  Moon,
  Star
} from 'lucide-vue-next';
import { Card, Badge, Avatar } from '../ui';

const props = defineProps({
  member: {
    type: Object,
    required: true
  },
  type: {
    type: String,
    default: 'team' // 'team' or 'freelancer'
  }
});

const emit = defineEmits(['view-details']);

const getStatusColor = (status) => {
  switch (status.toLowerCase()) {
    case 'working':
    case 'occupied': return 'text-emerald-500 bg-emerald-500/10 border-emerald-500/20';
    case 'free': return 'text-[var(--accent-color)] bg-[var(--accent-color)]/10 border-[var(--accent-color)]/20';
    case 'offline': return 'text-slate-500 bg-slate-500/10 border-slate-500/20';
    default: return 'text-slate-500 bg-slate-500/10 border-slate-500/20';
  }
};

const getStatusIcon = (status) => {
  switch (status.toLowerCase()) {
    case 'working':
    case 'occupied': return Zap;
    case 'free': return Coffee;
    case 'offline': return Moon;
    default: return Clock;
  }
};
</script>

<template>
  <div class="group relative">
    <!-- Glow Backdrop -->
    <div 
      class="absolute -inset-0.5 bg-gradient-to-r rounded-[2.5rem] opacity-0 group-hover:opacity-100 transition duration-500 blur-sm"
      :class="member.status === 'Working' || member.status === 'Occupied' ? 'from-emerald-500/20 to-cyan-500/20' : 'from-[var(--accent-color)]/20 to-transparent'"
    ></div>

    <Card class="relative overflow-hidden transition-all duration-500 group-hover:-translate-y-2 hover:shadow-2xl hover:shadow-black/5 p-6 border-[var(--border-color)] hover:border-[var(--accent-color)]/30">
      <div class="flex flex-col h-full">
        <!-- Top Actions -->
        <div class="flex justify-between items-start mb-6">
          <div 
            class="px-3 py-1.5 rounded-2xl border text-[10px] font-black uppercase tracking-widest flex items-center gap-2 transition-all"
            :class="getStatusColor(member.status)"
          >
            <component :is="getStatusIcon(member.status)" class="h-3 w-3" />
            {{ member.status }}
          </div>
          <button class="p-2 rounded-xl text-[var(--text-muted)] hover:bg-[var(--bg-main)] hover:text-[var(--text-main)] transition-all">
            <MoreVertical class="h-4 w-4" />
          </button>
        </div>

        <!-- Identity -->
        <div class="flex flex-col items-center text-center mb-6">
          <div class="relative mb-4 group-hover:scale-110 transition-transform duration-500">
            <Avatar :name="member.name" size="xl" class="border-4 border-[var(--bg-card)] shadow-xl" />
            <div 
              class="absolute bottom-1 right-1 h-4 w-4 rounded-full border-2 border-[var(--bg-card)] shadow-sm"
              :class="{
                'bg-emerald-500 animate-pulse': member.status === 'Working' || member.status === 'Occupied',
                'bg-[var(--accent-color)]': member.status === 'Free',
                'bg-slate-400': member.status === 'Offline'
              }"
            ></div>
          </div>
          <h3 class="text-xl font-black text-[var(--text-main)] tracking-tight mb-1 group-hover:text-[var(--accent-color)] transition-colors">
            {{ member.name }}
            <span v-if="member.active_task_count >= 3" title="High Workload" class="ml-1">⚠️</span>
          </h3>
          <p class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-[0.2em] opacity-60">{{ member.role }}</p>
        </div>

        <!-- Stats Grid -->
        <div class="grid grid-cols-2 gap-3 mb-8">
          <div class="bg-[var(--bg-main)]/50 p-3 rounded-2xl border border-[var(--border-color)]/50 text-center">
            <p class="text-[9px] font-black text-[var(--text-muted)] uppercase tracking-tighter mb-1">Projects</p>
            <p class="text-lg font-black text-[var(--text-main)]">{{ member.projectsCount || 0 }}</p>
          </div>
          <div class="bg-[var(--bg-main)]/50 p-3 rounded-2xl border border-[var(--border-color)]/50 text-center">
            <p class="text-[9px] font-black text-[var(--text-muted)] uppercase tracking-tighter mb-1">XP</p>
            <p class="text-lg font-black text-[var(--text-main)]">{{ member.xp || 'N/A' }}</p>
          </div>
          <div v-if="member.rating" class="col-span-2 bg-amber-500/5 p-3 rounded-2xl border border-amber-500/10 text-center flex items-center justify-center gap-2">
            <Star class="h-3 w-3 text-amber-500 fill-amber-500" />
            <span class="text-sm font-black text-[var(--text-main)]">{{ member.rating }}</span>
            <span class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest">Rating</span>
          </div>
        </div>

        <!-- Actions -->
        <div class="mt-auto">
          <button 
            @click="emit('view-details', member)"
            class="w-full flex items-center justify-center gap-2 py-3 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)] text-[10px] font-black uppercase tracking-widest text-[var(--text-main)] hover:bg-[var(--accent-color)] hover:text-white hover:border-transparent transition-all duration-300 group/btn"
          >
            More Details
            <ExternalLink class="h-3 w-3 group-hover/btn:translate-x-0.5 group-hover/btn:-translate-y-0.5 transition-transform" />
          </button>
        </div>
      </div>

      <!-- Accent line -->
      <div 
        class="absolute bottom-0 inset-x-0 h-1 transition-all duration-500 scale-x-0 group-hover:scale-x-100 origin-left"
        :class="member.status === 'Working' || member.status === 'Occupied' ? 'bg-emerald-500' : 'bg-[var(--accent-color)]'"
      ></div>
    </Card>
  </div>
</template>
