<script setup>
import { Calendar, Users, ExternalLink, Clock } from 'lucide-vue-next';
import Card from '../ui/Card.vue';
import Badge from '../ui/Badge.vue';

defineProps({
  project: {
    type: Object,
    required: true
  }
});

const getStatusColor = (status) => {
  const s = (status || '').toLowerCase();

  switch (s) {
    case 'inprogress': return 'info';
    case 'pending': return 'default';
    case 'review': return 'review';
    case 'completed':
    case 'done': return 'success';
    default: return 'default';
  }
};
</script>

<template>
  <router-link :to="`/employee/projects/${project.project_id}`" class="block group">
    <Card class="h-full border-[var(--border-color)] hover:border-[var(--accent-color)]/50 transition-all duration-300">
      <div class="flex flex-col h-full">
        <div class="flex justify-between items-start mb-4">
          <Badge :variant="getStatusColor(project.status)">{{ project.status }}</Badge>
          <span class="text-[10px] font-black uppercase text-[var(--text-muted)] flex items-center gap-1">
            <Clock class="h-3 w-3" />
            {{ project.deadline }}
          </span>
        </div>

        <h3 class="text-xl font-bold text-[var(--text-main)] mb-2 group-hover:text-[var(--accent-color)] transition-colors">
          {{ project.title }}
        </h3>
        <p class="text-sm text-[var(--text-muted)] line-clamp-2 mb-6 flex-1">
          {{ project.description }}
        </p>

        <div class="flex items-center justify-between pt-4 border-t border-[var(--border-color)]">
          <div class="flex -space-x-2">
            <div v-for="i in 3" :key="i" class="h-8 w-8 rounded-full bg-[var(--bg-main)] border-2 border-[var(--bg-card)] flex items-center justify-center text-[10px] font-bold">
              {{ ['AS', 'MK', 'TR'][i-1] }}
            </div>
          </div>
          <div class="flex items-center gap-4 text-[var(--text-muted)]">
            <div class="flex items-center gap-1 text-xs">
              <Users class="h-3.5 w-3.5" />
              <span>4</span>
            </div>
            <ExternalLink class="h-4 w-4 group-hover:translate-x-1 group-hover:-translate-y-1 transition-transform" />
          </div>
        </div>
      </div>
    </Card>
  </router-link>
</template>
