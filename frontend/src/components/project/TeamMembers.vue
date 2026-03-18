<script setup>
import { Mail, MessageSquare } from 'lucide-vue-next';
import Card from '../ui/Card.vue';
import Avatar from '../ui/Avatar.vue';

defineProps({
  members: {
    type: Array,
    required: true
  }
});
</script>

<template>
  <Card class="p-0 border-[var(--border-color)] overflow-hidden">
    <div class="p-6 border-b border-[var(--border-color)] bg-[var(--bg-main)]/30">
      <h3 class="text-sm font-black uppercase tracking-widest text-[var(--text-main)] flex items-center gap-2">
        <MessageSquare class="h-4 w-4 text-[var(--accent-color)]" />
        Collaboration Team
      </h3>
    </div>
    
    <div class="p-4 space-y-3">
      <div 
        v-for="member in members" 
        :key="member.id"
        class="p-3 rounded-2xl bg-[var(--bg-main)]/50 border border-transparent hover:border-[var(--border-color)] hover:bg-[var(--bg-card)] transition-all flex items-center justify-between group"
      >
        <div class="flex items-center gap-3">
          <Avatar :name="member.name" size="sm" />
          <div>
            <p class="text-xs font-bold text-[var(--text-main)] group-hover:text-[var(--accent-color)] transition-colors">{{ member.name }}</p>
            <p class="text-[10px] text-[var(--text-muted)] font-medium uppercase tracking-tighter">{{ member.role }}</p>
          </div>
        </div>
        
        <div class="flex items-center gap-1.5 opacity-0 group-hover:opacity-100 transition-opacity">
          <button class="p-1.5 rounded-lg bg-[var(--bg-main)] text-[var(--text-muted)] hover:text-[var(--accent-color)] transition-colors">
            <Mail class="h-3.5 w-3.5" />
          </button>
          <button class="p-1.5 rounded-lg bg-[var(--bg-main)] text-[var(--text-muted)] hover:text-[var(--accent-color)] transition-colors">
            <MessageSquare class="h-3.5 w-3.5" />
          </button>
        </div>
      </div>
    </div>
  </Card>
</template>
