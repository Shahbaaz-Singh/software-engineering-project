<script setup>
import { ref } from 'vue';
import Sidebar from './Sidebar.vue';
import Navbar from './Navbar.vue';

const isSidebarOpen = ref(false);

const toggleSidebar = () => {
  isSidebarOpen.value = !isSidebarOpen.value;
};
</script>

<template>
  <div class="flex h-screen bg-[var(--bg-main)] overflow-hidden font-sans text-[var(--text-main)] transition-colors duration-300">
    <!-- Sidebar -->
    <Sidebar :isOpen="isSidebarOpen" @close="isSidebarOpen = false" />

    <!-- Mobile Overlay -->
    <div 
      v-if="isSidebarOpen" 
      @click="isSidebarOpen = false"
      class="fixed inset-0 bg-slate-900/40 backdrop-blur-sm z-40 lg:hidden transition-opacity"
    ></div>

    <!-- Main Content -->
    <div class="flex-1 flex flex-col min-w-0 overflow-hidden">
      <Navbar @open-sidebar="toggleSidebar" />
      
      <main class="flex-1 overflow-y-auto p-4 lg:p-8 scroll-smooth">
        <div class="max-w-7xl mx-auto space-y-6 lg:space-y-8">
          <slot />
        </div>
      </main>
    </div>
  </div>
</template>
