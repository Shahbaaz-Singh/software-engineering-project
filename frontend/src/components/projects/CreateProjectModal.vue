<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { 
  X, 
  Briefcase, 
  User, 
  Calendar, 
  Layers, 
  DollarSign,
  Plus,
  Rocket,
  CheckCircle2
} from 'lucide-vue-next';
import { Button } from '../ui';

const props = defineProps({
  isOpen: Boolean
});

const emit = defineEmits(['close', 'confirm']);

const form = ref({
  name: '',
  client: '',
  category: 'web-design',
  deadline: '',
  description: '',
  budget: ''
});

const categories = [
  { value: 'web-design', label: 'Web Design' },
  { value: 'development', label: 'Development' },
  { value: 'marketing', label: 'Marketing' },
  { value: 'branding', label: 'Branding' },
  { value: 'seo', label: 'SEO' },
];

const handleClose = () => {
  emit('close');
};

const handleSubmit = () => {
  // Simulate submission
  emit('confirm', { ...form.value, id: Date.now(), status: 'In Progress', progress: 0 });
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
                <Rocket class="h-6 w-6" />
              </div>
              <div>
                <h2 class="text-2xl font-black text-[var(--text-main)] tracking-tight uppercase">Launch Project</h2>
                <p class="text-xs text-[var(--text-muted)] font-bold uppercase tracking-widest">Setup your new initiative</p>
              </div>
            </div>
            <button @click="handleClose" class="h-10 w-10 rounded-xl hover:bg-red-50 hover:text-red-500 text-[var(--text-muted)] flex items-center justify-center transition-all group">
              <X class="h-6 w-6 group-hover:rotate-90 transition-transform duration-300" />
            </button>
          </div>

          <!-- Body -->
          <div class="flex-1 overflow-y-auto p-6 sm:p-8 space-y-8 custom-scrollbar">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <!-- Project Name -->
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <Briefcase class="h-3 w-3" /> Project Title
                </label>
                <input 
                  v-model="form.name"
                  type="text" 
                  placeholder="e.g. Acme Dashboard Redesign"
                  class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl px-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all placeholder:text-slate-400"
                />
              </div>

              <!-- Client Name -->
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <User class="h-3 w-3" /> Client Name
                </label>
                <input 
                  v-model="form.client"
                  type="text" 
                  placeholder="e.g. Acme Corp"
                  class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl px-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all placeholder:text-slate-400"
                />
              </div>

              <!-- Category -->
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <Layers class="h-3 w-3" /> Category
                </label>
                <select 
                  v-model="form.category"
                  class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl px-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all appearance-none cursor-pointer"
                >
                  <option v-for="cat in categories" :key="cat.value" :value="cat.value">{{ cat.label }}</option>
                </select>
              </div>

              <!-- Deadline -->
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <Calendar class="h-3 w-3" /> Deadline
                </label>
                <input 
                  v-model="form.deadline"
                  type="date" 
                  class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl px-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all"
                />
              </div>

              <!-- Budget (Full Width on mobile) -->
              <div class="space-y-2 md:col-span-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  <DollarSign class="h-3 w-3" /> Estimated Budget
                </label>
                <div class="relative">
                  <span class="absolute left-5 top-1/2 -translate-y-1/2 text-slate-400 font-bold">$</span>
                  <input 
                    v-model="form.budget"
                    type="number" 
                    placeholder="5,000.00"
                    class="w-full bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-2xl pl-10 pr-5 py-3 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all placeholder:text-slate-400"
                  />
                </div>
              </div>

              <!-- Description -->
              <div class="space-y-2 md:col-span-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest flex items-center gap-2 px-1">
                  Description & Goal
                </label>
                <textarea 
                  v-model="form.description"
                  rows="4"
                  placeholder="Tell us about the project objectives..."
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
              <CheckCircle2 class="h-4 w-4" />
              Launch Project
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
