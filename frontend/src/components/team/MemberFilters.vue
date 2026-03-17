<script setup>
import { Search, Filter } from 'lucide-vue-next';

const props = defineProps({
  searchQuery: String,
  activeFilter: String,
  filters: Array,
  title: String
});

const emit = defineEmits(['update:searchQuery', 'update:activeFilter']);
</script>

<template>
  <div class="flex flex-col xl:flex-row gap-6 items-stretch xl:items-center">
    <!-- Search -->
    <div class="flex-1 relative group">
      <div class="absolute inset-0 bg-[var(--accent-color)]/5 blur-2xl group-focus-within:bg-[var(--accent-color)]/10 transition-all rounded-3xl"></div>
      <div class="relative bg-[var(--bg-card)] border border-[var(--border-color)] group-focus-within:border-[var(--accent-color)]/40 rounded-3xl flex items-center px-6 transition-all duration-300">
        <Search class="h-5 w-5 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-colors" />
        <input 
          :value="searchQuery"
          @input="emit('update:searchQuery', $event.target.value)"
          type="text" 
          :placeholder="`Find a ${title}...`" 
          class="w-full bg-transparent border-none outline-none focus:ring-0 py-5 px-4 text-sm font-bold text-[var(--text-main)] placeholder:text-slate-500"
        />
      </div>
    </div>

    <!-- Filters -->
    <div class="flex items-center gap-3 overflow-x-auto pb-2 xl:pb-0 no-scrollbar">
      <div class="bg-[var(--bg-card)] border border-[var(--border-color)] p-1.5 rounded-full flex items-center gap-1">
        <button 
          v-for="f in filters" 
          :key="f.value"
          @click="emit('update:activeFilter', f.value)"
          :class="[
            'px-6 py-2.5 rounded-full text-[10px] font-black uppercase tracking-widest transition-all duration-300',
            activeFilter === f.value 
              ? 'bg-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' 
              : 'text-[var(--text-muted)] hover:text-[var(--text-main)] hover:bg-[var(--bg-main)]'
          ]"
        >
          {{ f.label }}
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.no-scrollbar::-webkit-scrollbar {
  display: none;
}
</style>
