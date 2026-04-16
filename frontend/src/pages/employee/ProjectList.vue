<script setup>
import { ref, computed } from 'vue';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import ProjectCard from '../../components/project/ProjectCard.vue';
import { Briefcase, Search, Filter, LayoutGrid, List } from 'lucide-vue-next';

const searchQuery = ref('');
const activeTab = ref('all');
const viewMode = ref('grid');

const projects = [
  { id: 1, name: 'SaaS Platform Redesign', description: 'Modernizing the user interface for our primary client platform.', status: 'In Progress', deadline: 'Mar 25', category: 'Design' },
  { id: 2, name: 'E-commerce SEO', description: 'Optimizing organic search performance for the Nike Global store.', status: 'Review', deadline: 'Mar 28', category: 'Marketing' },
  { id: 3, name: 'Web 3 Branding', description: 'Developing a new brand identity for a decentralized finance protocol.', status: 'In Progress', deadline: 'Apr 02', category: 'Branding' },
  { id: 4, name: 'Mobile App Backend', description: 'Building a scalable API for a new social media application.', status: 'Completed', deadline: 'Mar 10', category: 'Development' },
  { id: 5, name: 'Email Marketing', description: 'Monthly campaign management for a large tech enterprise.', status: 'Pending', deadline: 'Apr 15', category: 'Marketing' },
  { id: 6, name: 'Logo Design', description: 'New visual identity for a green energy startup.', status: 'In Progress', deadline: 'Apr 05', category: 'Design' },
];

const filteredProjects = computed(() => {
  return projects.filter(p => {
    const matchesSearch = p.name.toLowerCase().includes(searchQuery.value.toLowerCase());
    const matchesTab = activeTab.value === 'all' || p.status.toLowerCase() === activeTab.value.toLowerCase();
    return matchesSearch && matchesTab;
  });
});

const tabs = ['all', 'in progress', 'review', 'pending', 'completed'];
</script>

<template>
  <DashboardLayout>
    <div class="space-y-8">
      <!-- Header -->
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div>
          <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tight flex items-center gap-3">
            <Briefcase class="h-8 w-8 text-[var(--accent-color)]" />
            My Projects
          </h1>
          <p class="text-[var(--text-muted)] font-medium">Manage and track your assigned tasks and deliverables.</p>
        </div>
        
        <div class="flex items-center gap-2">
          <div class="relative group">
            <Search class="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-colors" />
            <input 
              v-model="searchQuery"
              type="text" 
              placeholder="Search projects..." 
              class="pl-10 pr-4 py-2 bg-[var(--bg-card)] border border-[var(--border-color)] rounded-xl text-sm w-64 focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] transition-all"
            />
          </div>
          <button class="p-2.5 bg-[var(--bg-card)] border border-[var(--border-color)] rounded-xl text-[var(--text-muted)] hover:text-[var(--text-main)] transition-all">
            <Filter class="h-4 w-4" />
          </button>
        </div>
      </div>

      <!-- Filters & View Toggle -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-[var(--border-color)] pb-4">
        <div class="flex items-center gap-2 overflow-x-auto no-scrollbar">
          <button 
            v-for="tab in tabs" 
            :key="tab"
            @click="activeTab = tab"
            class="px-4 py-2 rounded-full text-xs font-black uppercase tracking-wider transition-all whitespace-nowrap"
            :class="activeTab === tab 
              ? 'bg-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' 
              : 'text-[var(--text-muted)] hover:bg-[var(--bg-card)]'"
          >
            {{ tab }}
          </button>
        </div>

        <div class="flex items-center gap-1 bg-[var(--bg-card)] p-1 rounded-xl border border-[var(--border-color)]">
          <button 
            @click="viewMode = 'grid'"
            class="p-1.5 rounded-lg transition-all"
            :class="viewMode === 'grid' ? 'bg-[var(--bg-main)] text-[var(--accent-color)]' : 'text-[var(--text-muted)]'"
          >
            <LayoutGrid class="h-4 w-4" />
          </button>
          <button 
            @click="viewMode = 'list'"
            class="p-1.5 rounded-lg transition-all"
            :class="viewMode === 'list' ? 'bg-[var(--bg-main)] text-[var(--accent-color)]' : 'text-[var(--text-muted)]'"
          >
            <List class="h-4 w-4" />
          </button>
        </div>
      </div>

      <!-- Project Grid / List -->
      <div 
        v-if="filteredProjects.length > 0"
        :class="viewMode === 'grid' 
          ? 'grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6' 
          : 'flex flex-col gap-4'"
      >
        <ProjectCard 
          v-for="project in filteredProjects" 
          :key="project.id" 
          :project="project" 
        />
      </div>

      <!-- Empty State -->
      <div v-else class="flex flex-col items-center justify-center py-20 text-center">
        <div class="h-20 w-20 rounded-full bg-[var(--bg-card)] flex items-center justify-center text-[var(--text-muted)] mb-4 border border-dashed border-[var(--border-color)]">
          <Briefcase class="h-10 w-10 opacity-20" />
        </div>
        <h3 class="text-lg font-bold text-[var(--text-main)]">No projects found</h3>
        <p class="text-sm text-[var(--text-muted)]">Try adjusting your search or filters.</p>
      </div>
    </div>
  </DashboardLayout>
</template>
