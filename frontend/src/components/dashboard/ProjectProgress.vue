<script setup>
import { Card, Avatar } from '../ui';
import { MoreHorizontal } from 'lucide-vue-next';

const props = defineProps({
  projects: {
    type: Array,
    required: true
  }
});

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
            <Avatar 
              v-for="member in proj.team" 
              :key="member.id" 
              :name="member.name" 
              size="xs" 
              class="border-2 border-[var(--bg-card)]"
            />
          </div>
          <span class="text-xs font-bold text-[var(--text-main)] transition-colors">{{ proj.progress }}%</span>
        </div>
      </div>
    </div>
  </Card>
</template>
