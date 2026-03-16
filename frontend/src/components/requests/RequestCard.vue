<script setup>
import { 
  MoreHorizontal, 
  ArrowUpRight, 
  Clock, 
  CheckCircle2, 
  AlertCircle 
} from 'lucide-vue-next';
import { Card, Badge, Avatar } from '../ui';

const props = defineProps({
  request: {
    type: Object,
    required: true
  }
});

const getStatusVariant = (status) => {
  switch (status) {
    case 'urgent': return 'danger';
    case 'reviewing': return 'warning';
    case 'pending': return 'info';
    case 'completed': return 'success';
    default: return 'default';
  }
};

const getStatusIcon = (status) => {
  switch (status) {
    case 'urgent': return AlertCircle;
    case 'reviewing': return Clock;
    case 'pending': return Clock;
    case 'completed': return CheckCircle2;
    default: return AlertCircle;
  }
};
</script>

<template>
  <div class="group relative h-full">
    <!-- Animated Background Glow -->
    <div 
      class="absolute -inset-0.5 bg-gradient-to-r cursor-pointer rounded-[2rem] opacity-0 group-hover:opacity-100 transition duration-500 blur-sm"
      :class="[
        request.status === 'urgent' ? 'from-rose-500/20 to-orange-500/20' : 
        request.status === 'completed' ? 'from-emerald-500/20 to-teal-500/20' : 
        'from-[var(--accent-color)]/20 to-[var(--accent-color)]/5'
      ]"
    ></div>
    
    <router-link :to="`/requests/${request.id}`" class="h-full relative overflow-hidden transition-all duration-300 group-hover:-translate-y-1 hover:shadow-2xl hover:shadow-black/5 flex flex-col cursor-pointer">
      <div class="p-6 flex-1 flex flex-col">
        <!-- Top Header: Badge & Actions -->
        <div class="flex items-center justify-between mb-5">
          <Badge :variant="getStatusVariant(request.status)" class="capitalize flex items-center gap-1.5 px-2.5 py-1 text-[10px] font-bold tracking-wider">
            <component :is="getStatusIcon(request.status)" class="h-3 w-3" />
            {{ request.status }}
          </Badge>
          <div class="flex items-center gap-2">
            <span class="text-[10px] uppercase font-bold text-[var(--text-muted)] tracking-widest">{{ request.date }}</span>
            <button @click.prevent class="p-1.5 rounded-lg hover:bg-[var(--bg-main)] text-[var(--text-muted)] hover:text-[var(--text-main)] transition-colors">
              <MoreHorizontal class="h-4 w-4" />
            </button>
          </div>
        </div>

        <!-- Main Info -->
        <div class="mb-4">
          <h3 class="text-xl font-bold text-[var(--text-main)] leading-tight group-hover:text-[var(--accent-color)] transition-colors mb-2">
            {{ request.project }}
          </h3>
          <div class="flex items-center gap-2 text-sm text-[var(--text-muted)]">
            <span class="font-semibold text-[var(--accent-color)] bg-[var(--accent-color)]/10 px-2 py-0.5 rounded text-xs">{{ request.client }}</span>
          </div>
        </div>

        <p class="text-sm text-[var(--text-muted)] line-clamp-2 mb-6 leading-relaxed">
          {{ request.description }}
        </p>

        <!-- Footer Stats -->
        <div class="mt-auto pt-6 border-t border-[var(--border-color)]/50 grid grid-cols-2 gap-4">
          <div class="flex flex-col">
            <span class="text-[10px] uppercase font-bold text-[var(--text-muted)] tracking-wider mb-1">Budget</span>
            <span class="text-sm font-bold text-[var(--text-main)]">{{ request.budget }}</span>
          </div>
          <div class="flex flex-col items-end">
            <span class="text-[10px] uppercase font-bold text-[var(--text-muted)] tracking-wider mb-1">Requester</span>
            <div class="flex items-center gap-1.5">
              <span class="text-sm font-medium text-[var(--text-main)]">{{ request.requester }}</span>
              <Avatar :name="request.requester" size="xs" />
            </div>
          </div>
        </div>
      </div>

      <!-- Hover Action Overlay -->
      <div class="absolute bottom-0 inset-x-0 h-1 bg-[var(--accent-color)] scale-x-0 group-hover:scale-x-100 transition-transform duration-500 origin-left"></div>
      
      <!-- Quick View Button -->
      <div class="absolute right-4 top-1/2 -translate-y-1/2 opacity-0 group-hover:opacity-100 transition-all duration-300 translate-x-4 group-hover:translate-x-0">
         <div class="bg-[var(--accent-color)] text-white p-3 rounded-2xl shadow-xl shadow-[var(--accent-color)]/30 hover:scale-110 active:scale-95 transition-all">
            <ArrowUpRight class="h-5 w-5" />
         </div>
      </div>
    </router-link>
  </div>
</template>
