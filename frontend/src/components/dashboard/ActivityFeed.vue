<script setup>
import { Card } from '../ui';
import { 
  FileCheck, 
  MessageCircle, 
  UserPlus, 
  RefreshCw 
} from 'lucide-vue-next';

const activities = [
  { 
    id: 1, 
    type: 'file', 
    user: 'Sonal Varma', 
    action: 'uploaded 3 files to', 
    target: 'Brand Redesign', 
    time: '30m ago',
    icon: FileCheck,
    iconColor: 'text-indigo-600',
    iconBg: 'bg-indigo-500/10'
  },
  { 
    id: 2, 
    type: 'comment', 
    user: 'Rahul Joshi', 
    action: 'commented on', 
    target: 'SEO Strategy', 
    time: '1h ago',
    icon: MessageCircle,
    iconColor: 'text-emerald-600',
    iconBg: 'bg-emerald-500/10'
  },
  { 
    id: 3, 
    type: 'member', 
    user: 'Arjun Sharma', 
    action: 'added', 
    target: 'Priya Patel', 
    time: 'Yesterday',
    icon: UserPlus,
    iconColor: 'text-amber-600',
    iconBg: 'bg-amber-500/10'
  },
  { 
    id: 4, 
    type: 'update', 
    user: 'Deepak Rao', 
    action: 'updated status of', 
    target: 'Landing Page', 
    time: '2 days ago',
    icon: RefreshCw,
    iconColor: 'text-blue-600',
    iconBg: 'bg-blue-500/10'
  }
];
</script>

<template>
  <Card class="">
    <template #header>
      <h3 class="font-bold text-[var(--text-main)] transition-colors">Activity Timeline</h3>
    </template>

    <div class="relative space-y-6 before:absolute before:left-[19px] before:top-2 before:bottom-2 before:w-0.5 before:bg-[var(--border-color)] transition-colors">
      <div v-for="item in activities" :key="item.id" class="relative flex items-start gap-4 z-10">
        <div :class="['h-10 w-10 flex-shrink-0 rounded-full border-4 border-[var(--bg-card)] flex items-center justify-center transition-colors', item.iconBg]">
          <component :is="item.icon" :class="['h-4 w-4', item.iconColor]" />
        </div>
        
        <div class="flex-1 min-w-0 pt-1">
          <p class="text-sm text-[var(--text-muted)] leading-relaxed transition-colors">
            <span class="font-bold text-[var(--text-main)]">{{ item.user }}</span>
            {{ item.action }}
            <span class="font-semibold text-[var(--accent-color)]">{{ item.target }}</span>
          </p>
          <span class="text-xs text-[var(--text-muted)] opacity-70 mt-1 block transition-colors">{{ item.time }}</span>
        </div>
      </div>
    </div>
  </Card>
</template>
