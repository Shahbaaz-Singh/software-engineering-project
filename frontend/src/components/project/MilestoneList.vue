<script setup>
import { CheckCircle2, Circle, Clock, ChevronDown } from 'lucide-vue-next';
import Card from '../ui/Card.vue';
import Badge from '../ui/Badge.vue';

const props = defineProps({
  milestones: {
    type: Array,
    required: true
  },
  isEditable: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['updateStatus']);

const getStatusColor = (status) => {
  switch (status) {
    case 'complete': return 'text-emerald-500';
    case 'inprogress': return 'text-blue-500';
    case 'due': return 'text-[var(--text-muted)]';
    default: return 'text-[var(--text-muted)]';
  }
};

const handleStatusChange = (milestoneId, event) => {
  emit('updateStatus', { id: milestoneId, status: event.target.value });
};
</script>

<template>
  <Card class="p-0 border-[var(--border-color)] overflow-hidden">
    <div class="p-6 border-b border-[var(--border-color)] bg-[var(--bg-main)]/30">
      <h3 class="text-sm font-black uppercase tracking-widest text-[var(--text-main)] flex items-center gap-2">
        <Clock class="h-4 w-4 text-[var(--accent-color)]" />
        Project Milestones
      </h3>
    </div>
    
    <div class="divide-y divide-[var(--border-color)]">
      <div 
        v-for="milestone in milestones" 
        :key="milestone.id"
        class="p-6 flex items-start gap-4 hover:bg-[var(--bg-main)]/50 transition-colors group"
      >
        <div class="mt-1 relative">
          <CheckCircle2 v-if="milestone.status === 'complete'" class="h-5 w-5 text-emerald-500" />
          <div v-else-if="milestone.status === 'inprogress'" class="h-5 w-5 rounded-full border-2 border-blue-500 border-t-transparent animate-spin"></div>
          <Circle v-else class="h-5 w-5 text-[var(--text-muted)] group-hover:text-[var(--text-main)] transition-colors" />
          <slot name="indicator" :milestone="milestone" />
        </div>
        
        <div class="flex-1">
          <div class="flex items-center justify-between mb-1">
            <h4 :class="['font-bold text-sm', milestone.status === 'complete' ? 'text-[var(--text-muted)] line-through' : 'text-[var(--text-main)]']">
              {{ milestone.title }}
            </h4>
            
            <div v-if="isEditable" class="relative group/select">
              <select 
                :value="milestone.status" 
                @change="handleStatusChange(milestone.id, $event)"
                class="appearance-none bg-[var(--bg-card)] border border-[var(--border-color)] text-[10px] font-black uppercase px-3 py-1 pr-8 rounded-lg text-[var(--text-main)] focus:outline-none focus:border-[var(--accent-color)] transition-all cursor-pointer"
              >
                <option value="due">Due</option>
                <option value="inprogress">In Progress</option>
                <option value="complete">Complete</option>
              </select>
              <ChevronDown class="h-3 w-3 absolute right-2 top-1/2 -translate-y-1/2 pointer-events-none text-[var(--text-muted)]" />
            </div>
            <span v-else class="text-[10px] font-black uppercase text-[var(--text-muted)]">{{ milestone.dueDate }}</span>
          </div>
          <p class="text-xs text-[var(--text-muted)] leading-relaxed">
            {{ milestone.description }}
          </p>
        </div>
      </div>
    </div>
  </Card>
</template>

