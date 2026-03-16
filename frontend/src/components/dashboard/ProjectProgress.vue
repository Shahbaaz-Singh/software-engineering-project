<script setup>
import { Card } from '../ui';
import { MoreHorizontal } from 'lucide-vue-next';

const projects = [
  { id: 1, name: 'Q1 Brand Refresh', progress: 75, team: 4, deadline: 'Mar 25' },
  { id: 2, name: 'Alpha SaaS UX', progress: 40, team: 3, deadline: 'Apr 12' },
  { id: 3, name: 'Crypto Web App', progress: 95, team: 5, deadline: 'Mar 18' },
];

const getProgressColor = (val) => {
  if (val > 80) return 'bg-[var(--accent-color)]';
  if (val > 50) return 'bg-emerald-400';
  return 'bg-emerald-200';
};
</script>

<template>
  <Card class="">
    <template #header>
      <div class="flex items-center justify-between">
        <h3 class="font-bold text-[var(--text-main)] transition-colors">Project Progress</h3>
        <button class="p-1 rounded-md text-[var(--text-muted)] hover:text-[var(--text-main)] transition-colors">
          <MoreHorizontal class="h-5 w-5" />
        </button>
      </div>
    </template>

    <div class="space-y-6">
      <div v-for="proj in projects" :key="proj.id" class="space-y-2">
        <div class="flex items-center justify-between text-sm transition-colors">
          <span class="font-semibold text-[var(--text-main)]">{{ proj.name }}</span>
          <span class="text-xs text-[var(--text-muted)]">Due: {{ proj.deadline }}</span>
        </div>
        
        <div class="h-2.5 w-full bg-[var(--bg-main)] rounded-full overflow-hidden transition-colors">
          <div 
            class="h-full rounded-full transition-all duration-1000 ease-out"
            :class="getProgressColor(proj.progress)"
            :style="{ width: `${proj.progress}%` }"
          ></div>
        </div>

        <div class="flex items-center justify-between">
          <div class="flex -space-x-2">
            <div v-for="i in proj.team" :key="i" class="h-6 w-6 rounded-full border-2 border-[var(--bg-card)] bg-[var(--bg-main)] flex items-center justify-center text-[8px] font-bold text-[var(--text-muted)] transition-colors">
              U{{ i }}
            </div>
          </div>
          <span class="text-xs font-bold text-[var(--text-main)] transition-colors">{{ proj.progress }}%</span>
        </div>
      </div>
    </div>
  </Card>
</template>
