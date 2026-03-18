<script setup>
import { ref } from 'vue';
import { Send, Paperclip } from 'lucide-vue-next';

const props = defineProps({
  placeholder: String,
  disabled: Boolean
});

const emit = defineEmits(['send']);
const text = ref('');

const handleSend = () => {
  if (text.value.trim() && !props.disabled) {
    emit('send', text.value);
    text.value = '';
  }
};
</script>

<template>
  <div class="relative flex items-center gap-3">
    <button 
      class="p-3 rounded-2xl bg-[var(--bg-card)] border border-[var(--border-color)] text-[var(--text-muted)] hover:text-[var(--accent-color)] hover:border-[var(--accent-color)] transition-all"
      :disabled="disabled"
    >
      <Paperclip class="h-5 w-5" />
    </button>
    
    <div class="relative flex-1 group">
      <input 
        v-model="text"
        type="text" 
        :placeholder="placeholder"
        :disabled="disabled"
        @keyup.enter="handleSend"
        class="w-full pl-6 pr-14 py-4 bg-[var(--bg-card)] border border-[var(--border-color)] rounded-[1.5rem] text-sm font-medium focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] transition-all disabled:opacity-50"
      />
      <button 
        @click="handleSend"
        :disabled="disabled || !text.trim()"
        class="absolute right-2 top-1/2 -translate-y-1/2 p-2.5 rounded-xl bg-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20 hover:scale-105 active:scale-95 transition-all disabled:opacity-50 disabled:scale-100 disabled:shadow-none"
      >
        <Send class="h-4 w-4" />
      </button>
    </div>
  </div>
</template>
