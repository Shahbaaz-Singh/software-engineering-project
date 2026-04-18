<script setup>
import { authState } from '../../store/auth';

defineProps({
  message: {
    type: Object,
    required: true
  },
  isMe: Boolean
});
</script>

<template>
  <div :class="['flex w-full', isMe ? 'justify-end' : 'justify-start']">
    <div :class="['max-w-[80%] flex items-end gap-3', isMe ? 'flex-row-reverse' : 'flex-row']">
      <!-- Avatar -->
      <div class="h-8 w-8 rounded-full bg-[var(--bg-main)] border border-[var(--border-color)] flex-shrink-0 flex items-center justify-center text-[10px] font-black overflow-hidden">
        <span v-if="!isMe">{{ message.sender ? message.sender.split(' ').map(n => n[0]).join('') : '?' }}</span>
        <span v-else class="text-[var(--accent-color)]">ME</span>
      </div>

      <!-- Bubble -->
      <div class="flex flex-col" :class="isMe ? 'items-end' : 'items-start'">
        <div 
          :class="[
            'px-5 py-3 rounded-[1.5rem] shadow-sm text-sm font-medium',
            isMe 
              ? 'bg-[var(--accent-color)] text-white rounded-br-none' 
              : 'bg-[var(--bg-card)] border border-[var(--border-color)] text-[var(--text-main)] rounded-bl-none'
          ]"
        >
          <div v-if="!isMe && message.role" class="text-[9px] font-black uppercase tracking-tighter text-[var(--accent-color)] mb-1 opacity-80">
            {{ message.role }}
          </div>
          {{ message.message }}
        </div>
        <span class="text-[9px] font-bold text-[var(--text-muted)] mt-1.5 uppercase tracking-widest px-1">
          {{ message.time }}
        </span>
      </div>
    </div>
  </div>
</template>
