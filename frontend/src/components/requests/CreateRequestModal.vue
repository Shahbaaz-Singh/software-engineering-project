<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { 
  X, 
  User, 
  Briefcase, 
  AlertTriangle, 
  DollarSign, 
  AlignLeft,
  CheckCircle2,
  Send,
  Plus
} from 'lucide-vue-next';
import { Button } from '../ui';

const props = defineProps({
  isOpen: Boolean
});

const emit = defineEmits(['close', 'confirm']);

const form = ref({
  client: '',
  project: '',
  requester: '',
  priority: 'medium',
  budget: '',
  description: ''
});

const priorities = [
  { value: 'low', label: 'Low', color: 'bg-slate-100 text-slate-600' },
  { value: 'medium', label: 'Medium', color: 'bg-blue-100 text-blue-600' },
  { value: 'high', label: 'High', color: 'bg-orange-100 text-orange-600' },
  { value: 'urgent', label: 'Urgent', color: 'bg-red-100 text-red-600' },
];

const handleClose = () => {
  emit('close');
};

const handleSubmit = () => {
  // Simulate submission
  emit('confirm', { 
    ...form.value, 
    id: Date.now(), 
    status: 'pending', 
    date: 'Just now' 
  });
  emit('close');
};

// Handle Escape key to close modal
const handleKeydown = (e) => {
  if (e.key === 'Escape' && props.isOpen) {
    handleClose();
  }
};

onMounted(() => {
  window.addEventListener('keydown', handleKeydown);
});

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown);
});
</script>

<template>
  <Teleport to="body">
    <Transition name="modal">
      <div v-if="isOpen" class="fixed inset-0 z-50 flex items-center justify-center p-4 sm:p-6">
        <!-- Backdrop -->
        <div class="absolute inset-0 bg-slate-900/60 backdrop-blur-sm" @click="handleClose"></div>

        <!-- Modal Content -->
        <div class="relative w-full max-w-2xl bg-[var(--bg-card)] rounded-[2.5rem] shadow-2xl border border-[var(--border-color)] overflow-hidden flex flex-col max-h-[90vh]">
          
          <!-- Header -->
          <div class="p-6 sm:p-8 border-b border-[var(--border-color)] flex items-center justify-between bg-gradient-to-br from-white to-[var(--bg-main)]/50 flex-shrink-0">
            <div class="flex items-center gap-4">
              <div class="h-12 w-12 rounded-2xl bg-[var(--accent-color)]/10 text-[var(--accent-color)] flex items-center justify-center shadow-inner">
                <Plus class="h-6 w-6" />
              </div>
              <div>
                <h2 class="text-2xl font-black text-[var(--text-main)] tracking-tight uppercase">Manual Request</h2>
                <p class="text-xs text-[var(--text-muted)] font-bold uppercase tracking-widest">Entry for offline leads</p>
              </div>
            </div>
            <button @click="handleClose" class="h-10 w-10 rounded-xl hover:bg-red-50 hover:text-red-500 text-[var(--text-muted)] flex items-center justify-center transition-all group">
              <X class="h-6 w-6 group-hover:rotate-90 transition-transform duration-300" />
            </button>
          </div>

          <!-- Body -->
          <div class="flex-1 overflow-y-auto p-6 sm:p-8 space-y-8 custom-scrollbar">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              
              <!-- Client Name -->
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <User class="h-3 w-3" /> Client / Agency
                </label>
                <input 
                  v-model="form.client"
                  type="text" 
                  placeholder="e.g. Tata Group"
                  class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl px-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all placeholder:text-slate-400"
                />
              </div>

              <!-- Requester -->
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  Point of Contact
                </label>
                <input 
                  v-model="form.requester"
                  type="text" 
                  placeholder="e.g. Aditi Sharma"
                  class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl px-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all placeholder:text-slate-400"
                />
              </div>

              <!-- Project Type -->
              <div class="space-y-2 md:col-span-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <Briefcase class="h-3 w-3" /> Project / Request Title
                </label>
                <input 
                  v-model="form.project"
                  type="text" 
                  placeholder="e.g. Website Audit & SEO Setup"
                  class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl px-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all placeholder:text-slate-400"
                />
              </div>

              <!-- Priority -->
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <AlertTriangle class="h-3 w-3" /> Priority Level
                </label>
                <div class="grid grid-cols-2 gap-2">
                  <button 
                    v-for="p in priorities" 
                    :key="p.value"
                    @click="form.priority = p.value"
                    type="button"
                    :class="[
                      'px-3 py-2.5 rounded-xl text-[10px] font-black uppercase tracking-widest transition-all border-2',
                      form.priority === p.value 
                        ? 'border-[var(--accent-color)] bg-[var(--accent-color)]/5 text-[var(--accent-color)]' 
                        : 'border-[var(--border-color)] text-[var(--text-muted)] hover:border-slate-300'
                    ]"
                  >
                    {{ p.label }}
                  </button>
                </div>
              </div>

              <!-- Budget -->
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <DollarSign class="h-3 w-3" /> Budget Range
                </label>
                <div class="relative">
                  <span class="absolute left-5 top-1/2 -translate-y-1/2 text-slate-400 font-bold">₹</span>
                  <input 
                    v-model="form.budget"
                    type="text" 
                    placeholder="e.g. 50000"
                    class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl pl-10 pr-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all placeholder:text-slate-400"
                  />
                </div>
              </div>

              <!-- Description -->
              <div class="space-y-2 md:col-span-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <AlignLeft class="h-3 w-3" /> Detailed Requirements
                </label>
                <textarea 
                  v-model="form.description"
                  rows="4"
                  placeholder="Outline what the client is looking for in this request..."
                  class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl px-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all resize-none placeholder:text-slate-400"
                ></textarea>
              </div>
            </div>
          </div>

          <!-- Footer -->
          <div class="p-6 sm:p-8 border-t border-[var(--border-color)] bg-[var(--bg-main)]/30 flex items-center justify-end gap-4 flex-shrink-0">
            <button 
              @click="handleClose"
              class="px-6 py-2.5 rounded-xl text-sm font-bold text-[var(--text-muted)] hover:text-[var(--text-main)] transition-colors"
            >
              Cancel
            </button>
            <Button 
              @click="handleSubmit"
              class="px-8 py-3 bg-[var(--accent-color)] text-white shadow-xl shadow-[var(--accent-color)]/20 flex items-center gap-2"
            >
              <Send class="h-4 w-4" />
              Create Request
            </Button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<style scoped>
.modal-enter-active,
.modal-leave-active {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}

.modal-enter-from .relative,
.modal-leave-to .relative {
  opacity: 0;
  transform: scale(0.9) translateY(20px);
}

.custom-scrollbar::-webkit-scrollbar {
  width: 5px;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: var(--border-color);
  border-radius: 10px;
}
</style>
