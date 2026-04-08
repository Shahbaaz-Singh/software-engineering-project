<script setup>
import { Card } from '../ui';
import { 
  FileCheck, 
  MessageCircle, 
  UserPlus, 
  RefreshCw 
} from 'lucide-vue-next';

import { computed } from 'vue';

const props = defineProps({
  activities: {
    type: Array,
    required: true
  }
});

const getIcon = (type) => {
  switch (type) {
    case 'comment': return MessageCircle;
    case 'project': return FileCheck;
    case 'member': return UserPlus;
    default: return RefreshCw;
  }
};

const getIconStyle = (type) => {
  switch (type) {
    case 'comment': return 'text-emerald-600 bg-emerald-500/10';
    case 'project': return 'text-indigo-600 bg-indigo-500/10';
    case 'member': return 'text-amber-600 bg-amber-500/10';
    default: return 'text-blue-600 bg-blue-500/10';
  }
};
</script>

<template>
  <Card class="">
    <template #header>
      <h3 class="font-bold text-[var(--text-main)] transition-colors">Activity Timeline</h3>
    </template>

    <div class="relative space-y-6 before:absolute before:left-[19px] before:top-2 before:bottom-2 before:w-0.5 before:bg-[var(--border-color)] transition-colors">
      <div v-for="item in activities" :key="item.id" class="relative flex items-start gap-4 z-10">
        <div :class="['h-10 w-10 flex-shrink-0 rounded-full border-4 border-[var(--bg-card)] flex items-center justify-center transition-colors', getIconStyle(item.type)]">
          <component :is="getIcon(item.type)" class="h-4 w-4" />
        </div>
        
        <div class="flex-1 min-w-0 pt-1">
          <p class="text-sm text-[var(--text-muted)] leading-relaxed transition-colors">
            <span class="font-bold text-[var(--text-main)]">{{ item.title }}</span>
            <span class="block text-xs mt-1">{{ item.description }}</span>
          </p>
          <span class="text-xs text-[var(--text-muted)] opacity-70 mt-1 block transition-colors">{{ item.timestamp }}</span>
        </div>
      </div>
    </div>
  </Card>
</template>
