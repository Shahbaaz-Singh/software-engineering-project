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
  },
  type: {
    type: String,
    default: 'task' // 'task' or 'milestone'
  }
});

const emit = defineEmits(['updateStatus']);

const getStatusColor = (status) => {
  const s = status?.toLowerCase();
  if (s === 'complete' || s === 'completed' || s === 'done') return 'text-emerald-500';
  if (s === 'inprogress' || s === 'in-progress') return 'text-blue-500';
  return 'text-[var(--text-muted)]';
};

const handleStatusChange = (milestoneId, event) => {
  emit('updateStatus', { id: milestoneId, status: event.target.value });
};
</script>

<template>
  <Card class="p-0 border-[var(--border-color)] overflow-hidden">
    <div class="p-6 border-b border-[var(--border-color)] bg-[var(--bg-main)]/30">
      <h3 class="text-xs font-black uppercase tracking-[0.2em] text-[var(--text-main)] flex items-center gap-2">
        <Clock class="h-4 w-4 text-[var(--accent-color)]" />
        {{ type === 'task' ? 'Operational Tasks' : 'Project Roadmap' }}
      </h3>
    </div>
    
    <div class="divide-y divide-[var(--border-color)]">
      <div 
        v-for="milestone in milestones" 
        :key="milestone.id"
        class="p-6 flex items-start gap-4 hover:bg-[var(--bg-main)]/50 transition-colors group"
      >
        <div class="mt-1 relative">
          <CheckCircle2 v-if="['complete', 'completed', 'done'].includes(milestone.status?.toLowerCase())" class="h-5 w-5 text-emerald-500" />
          <div v-else-if="['inprogress', 'in-progress'].includes(milestone.status?.toLowerCase())" class="h-5 w-5 rounded-full border-2 border-blue-500 border-t-transparent animate-spin"></div>
          <Circle v-else class="h-5 w-5 text-[var(--text-muted)] group-hover:text-[var(--text-main)] transition-colors" />
        </div>
        
        <div class="flex-1 min-w-0">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-1">
            <h4 :class="['font-black text-xs uppercase tracking-tight truncate', ['complete', 'completed', 'done'].includes(milestone.status?.toLowerCase()) ? 'text-[var(--text-muted)] line-through' : 'text-[var(--text-main)]']">
              {{ milestone.title }}
            </h4>
            
            <div v-if="isEditable" class="relative group/select">
              <select 
                :value="milestone.status?.toLowerCase()" 
                @change="handleStatusChange(milestone.id, $event)"
                class="appearance-none bg-[var(--bg-card)] border border-[var(--border-color)] text-[9px] font-black uppercase px-3 py-1 pr-8 rounded-lg text-[var(--text-main)] focus:outline-none focus:border-[var(--accent-color)] transition-all cursor-pointer"
              >
                <template v-if="type === 'task'">
                  <option value="todo">Todo</option>
                  <option value="inprogress">In Progress</option>
                  <option value="done">Done</option>
                </template>
                <template v-else>
                  <option value="upcoming">Upcoming</option>
                  <option value="in-progress">In-Progress</option>
                  <option value="completed">Completed</option>
                </template>
              </select>
              <ChevronDown class="h-3 w-3 absolute right-2 top-1/2 -translate-y-1/2 pointer-events-none text-[var(--text-muted)]" />
            </div>
            <span v-else class="text-[9px] font-black uppercase text-[var(--text-muted)] tracking-widest">{{ milestone.dueDate }}</span>
          </div>
          <p class="text-[10px] text-[var(--text-muted)] leading-relaxed font-bold uppercase tracking-tight">
            {{ milestone.description }}
          </p>
        </div>
      </div>
    </div>
  </Card>
</template>

