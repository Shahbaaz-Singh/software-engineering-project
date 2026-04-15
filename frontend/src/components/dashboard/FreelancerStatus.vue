<script setup>
import { Globe, ArrowRight, Zap, Coffee } from 'lucide-vue-next';
import { Card, Avatar, Badge, Button } from '../ui';

const props = defineProps({
  freelancers: {
    type: Array,
    default: () => []
  }
});
</script>

<template>
  <Card class="p-6 border-[var(--border-color)] overflow-hidden relative">
    <div class="flex items-center justify-between mb-6">
      <div class="flex items-center gap-2">
        <Globe class="h-5 w-5 text-violet-500" />
        <h3 class="font-black text-[var(--text-main)] tracking-tight">Talent <span class="text-violet-500">Pipeline</span></h3>
      </div>
      <button 
        @click="$router.push('/freelancers')"
        class="text-[10px] font-black text-[var(--text-muted)] hover:text-violet-500 uppercase tracking-widest transition-colors flex items-center gap-1 group"
      >
        Network
        <ArrowRight class="h-3 w-3 group-hover:translate-x-0.5 transition-transform" />
      </button>
    </div>

    <div class="space-y-4">
      <div 
        v-for="f in freelancers" 
        :key="f.user_id"
        class="flex items-center gap-4 p-3 rounded-2xl bg-[var(--bg-main)]/50 border border-transparent hover:border-violet-500/20 hover:bg-violet-500/5 transition-all group"
      >
        <Avatar :name="f.name" size="sm" class="group-hover:scale-110 transition-transform" />
        <div class="flex-1 min-w-0">
          <p class="text-sm font-black text-[var(--text-main)] truncate">{{ f.name }}</p>
          <p class="text-[10px] font-bold text-[var(--text-muted)] truncate uppercase tracking-tighter">{{ f.skills || 'Specialist' }}</p>
        </div>
        <div 
          class="h-8 w-8 rounded-xl flex items-center justify-center transition-all"
          :class="f.active_task_count > 0 ? 'bg-emerald-500/10 text-emerald-500' : 'bg-violet-500/10 text-violet-500'"
          :title="f.active_task_count > 0 ? 'Occupied' : 'Free Now'"
        >
          <Zap v-if="f.active_task_count > 0" class="h-4 w-4" />
          <Coffee v-else class="h-4 w-4" />
        </div>
      </div>

      <div v-if="freelancers.length === 0" class="text-center py-6 opacity-50">
        <p class="text-[10px] font-black uppercase tracking-widest text-[var(--text-muted)]">No freelancers active</p>
      </div>
    </div>

    <div class="mt-6">
      <Button 
        variant="outline" 
        class="w-full h-11 border-dashed border-2 border-[var(--border-color)] hover:border-violet-500/50 hover:text-violet-500 font-extrabold text-[9px] uppercase tracking-widest"
        @click="$router.push('/freelancers')"
      >
        Find New Talent
      </Button>
    </div>

    <!-- Background Decoration -->
    <div class="absolute -right-4 -bottom-4 h-24 w-24 bg-violet-500/5 rounded-full blur-2xl"></div>
  </Card>
</template>
