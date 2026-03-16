<script setup>
import { ref, onMounted } from 'vue';
import { Search, Bell, Menu, ChevronDown, Sun, Moon } from 'lucide-vue-next';
import Button from '../ui/Button.vue';
import Avatar from '../ui/Avatar.vue';

const isDark = ref(false);

const toggleTheme = () => {
  isDark.value = !isDark.value;
  if (isDark.value) {
    document.documentElement.classList.add('dark');
    localStorage.setItem('theme', 'dark');
  } else {
    document.documentElement.classList.remove('dark');
    localStorage.setItem('theme', 'light');
  }
};

onMounted(() => {
  const savedTheme = localStorage.getItem('theme');
  if (savedTheme === 'dark' || (!savedTheme && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
    isDark.value = true;
    document.documentElement.classList.add('dark');
  }
});

defineEmits(['open-sidebar']);
</script>

<template>
  <header class="h-16 border-b border-[var(--border-color)] bg-[var(--bg-card)]/80 backdrop-blur-md sticky top-0 z-40 w-full px-4 lg:px-8 flex items-center justify-between transition-colors duration-300">
    <!-- Mobile Menu Toggle -->
    <div class="flex items-center gap-4">
      <button @click="$emit('open-sidebar')" class="lg:hidden p-2 text-slate-500 hover:bg-slate-100 rounded-lg">
        <Menu class="h-5 w-5" />
      </button>
      
      <!-- Search Bar -->
      <div class="hidden md:flex items-center relative group">
        <Search class="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-colors" />
        <input 
          type="text" 
          placeholder="Search for projects, clients..." 
          class="pl-10 pr-4 py-2 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-lg text-sm w-64 lg:w-96 focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] transition-all text-[var(--text-main)]"
        />
      </div>
    </div>

    <!-- Actions -->
    <div class="flex items-center gap-2 lg:gap-4">
      <Button variant="ghost" size="icon" @click="toggleTheme" class="text-[var(--text-muted)]">
        <Sun v-if="isDark" class="h-5 w-5" />
        <Moon v-else class="h-5 w-5" />
      </Button>

      <Button variant="ghost" size="icon" class="relative">
        <Bell class="h-5 w-5 text-[var(--text-muted)]" />
        <span class="absolute top-1 right-1 h-2 w-2 bg-red-500 rounded-full border-2 border-[var(--bg-card)]"></span>
      </Button>
      
      <div class="h-6 w-px bg-[var(--border-color)] mx-1"></div>
      
      <button class="flex items-center gap-2 p-1.5 rounded-lg hover:bg-[var(--bg-main)] transition-colors text-left group">
        <Avatar name="John Doe" size="sm" class="group-hover:ring-2 ring-[var(--accent-color)] ring-offset-2 transition-all" />
        <div class="hidden sm:block">
          <p class="text-xs font-semibold text-[var(--text-main)] leading-tight">John Doe</p>
          <p class="text-[10px] text-[var(--text-muted)]">Agency Owner</p>
        </div>
        <ChevronDown class="h-4 w-4 text-[var(--text-muted)] group-hover:text-[var(--text-main)] transition-colors" />
      </button>
    </div>
  </header>
</template>
