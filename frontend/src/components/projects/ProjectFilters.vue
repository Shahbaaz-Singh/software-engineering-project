<script setup>
import { Search, SlidersHorizontal } from 'lucide-vue-next';

const props = defineProps({
  searchQuery: String,
  activeFilter: String,
  categories: Array
});

const emit = defineEmits(['update:searchQuery', 'update:activeFilter']);
</script>

<template>
  <div class="flex flex-col xl:flex-row gap-4 items-stretch xl:items-center">
    <!-- Search Bar -->
    <div class="flex-1 relative group">
      <div class="absolute inset-0 bg-[var(--accent-color)]/5 blur-2xl group-focus-within:bg-[var(--accent-color)]/10 transition-all rounded-3xl"></div>
      <div class="relative bg-[var(--bg-card)] border border-[var(--border-color)] group-focus-within:border-[var(--accent-color)]/40 rounded-2xl flex items-center px-4 transition-all duration-300">
        <Search class="h-5 w-5 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-colors" />
        <input 
          :value="searchQuery"
          @input="emit('update:searchQuery', $event.target.value)"
          type="text" 
          placeholder="Find a project..." 
          class="w-full bg-transparent border-none outline-none focus:ring-0 py-4 px-3 text-sm font-bold text-[var(--text-main)] placeholder:text-slate-500 placeholder:font-medium tracking-tight"
        />
        <div class="hidden sm:flex items-center gap-2 bg-[var(--bg-main)] px-2 py-1 rounded-lg border border-[var(--border-color)] text-[10px] font-black text-[var(--text-muted)] opacity-50">
          <kbd>CMD</kbd><kbd>K</kbd>
        </div>
      </div>
    </div>

    <!-- Filter Pills -->
    <div class="flex items-center gap-2 overflow-x-auto pb-2 xl:pb-0 no-scrollbar">
      <div class="flex items-center gap-1.5 px-3 py-2 text-[var(--text-muted)]">
        <SlidersHorizontal class="h-4 w-4" />
        <span class="text-[10px] font-black uppercase tracking-widest">Filter</span>
      </div>
      <button 
        v-for="cat in categories" 
        :key="cat.value"
        @click="emit('update:activeFilter', cat.value)"
        :class="[
          'px-6 py-2.5 rounded-2xl text-[11px] font-black uppercase tracking-widest whitespace-nowrap transition-all duration-500 border',
          activeFilter === cat.value 
            ? 'bg-[var(--accent-color)] border-[var(--accent-color)] text-white shadow-xl shadow-[var(--accent-color)]/30 scale-105' 
            : 'bg-[var(--bg-card)] border-[var(--border-color)] text-[var(--text-muted)] hover:border-[var(--accent-color)]/50 hover:text-[var(--text-main)] hover:scale-105'
        ]"
      >
        {{ cat.label }}
      </button>
    </div>
  </div>
</template>

<style scoped>
.no-scrollbar::-webkit-scrollbar {
  display: none;
}
.no-scrollbar {
  -ms-overflow-style: none;
  scrollbar-width: none;
}
</style>
