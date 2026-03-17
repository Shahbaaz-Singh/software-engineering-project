<script setup>
import { Search } from 'lucide-vue-next';

const props = defineProps({
  searchQuery: String,
  activeFilter: String,
  filters: Array
});

const emit = defineEmits(['update:searchQuery', 'update:activeFilter']);
</script>

<template>
  <div class="grid grid-cols-1 xl:grid-cols-4 gap-4 items-center">
    <!-- Search -->
    <div class="xl:col-span-2 relative group">
      <div class="absolute inset-0 bg-[var(--accent-color)]/5 blur-xl group-focus-within:bg-[var(--accent-color)]/10 transition-colors rounded-2xl"></div>
      <div class="relative bg-[var(--bg-card)] border border-[var(--border-color)] group-focus-within:border-[var(--accent-color)]/50 rounded-2xl flex items-center px-4 transition-all duration-300">
        <Search class="h-5 w-5 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-colors" />
        <input 
          :value="searchQuery"
          @input="emit('update:searchQuery', $event.target.value)"
          type="text" 
          placeholder="Search by client, project, or requester..." 
          class="w-full bg-transparent border-none outline-none focus:ring-0 py-3.5 px-3 text-sm text-[var(--text-main)] placeholder:text-slate-500"
        />
      </div>
    </div>

    <!-- Filter Chips -->
    <div class="xl:col-span-2 flex items-center gap-2 overflow-x-auto pb-2 xl:pb-0 no-scrollbar">
      <button 
        v-for="filter in filters" 
        :key="filter.value"
        @click="emit('update:activeFilter', filter.value)"
        :class="[
          'px-4 py-2 rounded-full text-sm font-medium whitespace-nowrap transition-all duration-300 border',
          activeFilter === filter.value 
            ? 'bg-[var(--accent-color)] border-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' 
            : 'bg-[var(--bg-card)] border-[var(--border-color)] text-[var(--text-muted)] hover:border-[var(--accent-color)]/30 hover:text-[var(--text-main)]'
        ]"
      >
        {{ filter.label }}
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
