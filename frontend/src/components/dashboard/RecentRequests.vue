<script setup>
import { Card, Badge, Button, Avatar } from '../ui';
import { MoreHorizontal, ArrowUpRight } from 'lucide-vue-next';

const props = defineProps({
  requests: {
    type: Array,
    required: true
  }
});

const getStatusVariant = (status) => {
  const s = status.toLowerCase();
  if (s === 'urgent' || s === 'blocked') return 'danger';
  if (s === 'reviewing' || s === 'todo') return 'warning';
  if (s === 'pending' || s === 'inprogress') return 'info';
  return 'default';
};
</script>

<template>
  <Card noPadding class="">
    <template #header>
      <div class="flex items-center justify-between">
        <h3 class="font-bold text-[var(--text-main)] transition-colors">Recent Requests</h3>
        <router-link to="/requests" class="text-xs font-semibold text-[var(--accent-color)] hover:opacity-80 flex items-center gap-1 group transition-colors">
          View all
          <ArrowUpRight class="h-3 w-3 group-hover:translate-x-0.5 group-hover:-translate-y-0.5 transition-transform" />
        </router-link>
      </div>
    </template>

    <div class="divide-y divide-[var(--border-color)] transition-colors">
      <router-link 
        v-for="req in requests" 
        :key="req.id" 
        :to="`/requests/${req.id}`"
        class="p-4 flex items-center gap-4 hover:bg-[var(--bg-main)]/50 transition-colors group cursor-pointer"
      >
        <Avatar :name="req.client" size="sm" />
        <div class="flex-1 min-w-0">
          <div class="flex items-center justify-between mb-1">
            <p class="text-sm font-semibold text-[var(--text-main)] truncate transition-colors">{{ req.title }}</p>
            <Badge :variant="getStatusVariant(req.status)" class="capitalize">{{ req.status }}</Badge>
          </div>
          <div class="flex items-center gap-2 text-xs text-[var(--text-muted)] transition-colors">
            <span class="font-medium text-[var(--text-main)] transition-colors">{{ req.client }}</span>
            <span>•</span>
            <span>{{ req.created_at }}</span>
          </div>
        </div>
        <button @click.prevent class="p-1 rounded-md text-[var(--text-muted)] opacity-0 group-hover:opacity-100 hover:bg-[var(--bg-main)] hover:text-[var(--text-main)] transition-all border border-transparent hover:border-[var(--border-color)]">
          <MoreHorizontal class="h-4 w-4" />
        </button>
      </router-link>
    </div>
  </Card>
</template>
